import asyncio
import json

import httpx
import pytest
from websockets.exceptions import ConnectionClosedOK

from a13n import Client, UnexpectedResponseError, types
from a13n import realtime as protocol
from tests.test_interaction import run_view

TICKET = {
    "audio_input_hz": 16000,
    "audio_output_hz": 24000,
    "expires_in": 60,
    "max_duration_seconds": 120,
    "run_id": "run_1",
    "session_id": "ses_1",
    "subprotocol": "a13n.realtime.v1",
    "thread_id": "thr_1",
    "ticket": "fixture-ticket",
    "websocket_path": "/api/v1/realtime/session-socket",
}


@pytest.mark.parametrize("seal", [False, True])
def test_realtime_frames_controls_and_authoritative_http_result(monkeypatch, seal):
    async def scenario():
        received = iter(
            [
                json.dumps({"type": "accepted", "run_id": "run_1", "session_id": "ses_1", "thread_id": "thr_1"}),
                b"\x01\x02",
                json.dumps({"type": "playback_position", "offset": 7}),
                b"\x03\x04",
                *([json.dumps({"type": "sealed", "run_id": "run_1", "status": "completed"})] if seal else []),
            ]
        )
        sent = []
        closed = []
        requests = []

        class Socket:
            subprotocol = "a13n.realtime.v1"

            async def recv(self):
                try:
                    return next(received)
                except StopIteration:
                    raise ConnectionClosedOK(None, None) from None

            async def send(self, data):
                sent.append(data if isinstance(data, bytes) else json.loads(data))

            async def close(self):
                closed.append(True)

        async def connect(url, **options):
            assert url == "wss://service.example/api/v1/realtime/session-socket"
            assert options["subprotocols"] == ["a13n.realtime.v1", "fixture-ticket"]
            assert options["proxy"] is None
            assert "additional_headers" not in options
            return Socket()

        def handle(request):
            requests.append((request.method, request.url.path))
            if request.method == "POST":
                assert json.loads(request.content)["agent_id"] == "agt_1"
                return httpx.Response(201, json=TICKET)
            return httpx.Response(200, json=run_view(status="completed"))

        monkeypatch.setattr(protocol, "_Connect", connect)
        async with Client(
            "https://service.example/prefix", "fixture-key", transport=httpx.MockTransport(handle)
        ) as client:
            ticket = await client.realtime.create_session(body=types.RealtimeSessionCreate(agent_id="agt_1"))
            assert "fixture-ticket" not in repr(ticket)
            async with client.realtime.connect(ticket) as socket:
                await socket.input("hello", ["asset_1"])
                await socket.send_audio(b"pcm")
                await socket.commit_audio()
                await socket.interrupt(7)
                await socket.stop()
                frames = [frame async for frame in socket]
                run = await socket.result()
            assert run.id == "run_1" and run.status == "completed"
        assert [f.offset for f in frames if isinstance(f, protocol.PCMFrame)] == [0, 7]
        assert isinstance(frames[0], protocol.AcceptedFrame)
        assert any(isinstance(f, protocol.SealedFrame) for f in frames) is seal
        assert sent == [
            {"type": "input", "text": "hello", "asset_ids": ["asset_1"], "respond": True},
            b"pcm",
            {"type": "audio_commit"},
            {"type": "interrupt", "played_bytes": 7},
            {"type": "stop"},
        ]
        assert closed == [True] and requests[-1] == ("GET", "/prefix/api/v1/runs/run_1")

    asyncio.run(scenario())


def test_realtime_ticket_refuses_foreign_destination():
    async def scenario():
        async with Client.public("https://service.example") as client:
            ticket = types.RealtimeSessionTicket.from_dict({**TICKET, "websocket_path": "//other.example/ws"})
            with pytest.raises(UnexpectedResponseError, match="origin-relative"):
                async with client.realtime.connect(ticket):
                    pytest.fail("unexpected connection")

    asyncio.run(scenario())


def test_realtime_known_server_message_uses_the_pinned_schema():
    from a13n.realtime import PlaybackPositionFrame, RealtimeConnection

    connection = RealtimeConnection(
        Client.public("https://service.example"), types.RealtimeSessionTicket.from_dict(TICKET)
    )
    assert isinstance(connection._parse('{"type":"playback_position","offset":1}'), PlaybackPositionFrame)
    with pytest.raises(UnexpectedResponseError, match="Malformed realtime"):
        connection._parse('{"type":"playback_position","offset":"1"}')
    assert connection._parse('{"type":"future_signal","data":42}').raw["data"] == 42

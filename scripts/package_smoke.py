"""Run with `python -I scripts/package_smoke.py` in an artifact-only environment."""

import asyncio
import sys
from importlib.metadata import PackageNotFoundError, requires, version
from importlib.resources import files
from pathlib import Path

import a13n


def verify_imports() -> None:
    assert Path(a13n.__file__).is_relative_to(Path(sys.prefix))
    assert a13n.__version__ == version("a13n")
    assert all("python-dateutil" not in requirement for requirement in requires("a13n") or ())
    try:
        version("python-dateutil")
    except PackageNotFoundError:
        pass
    else:
        raise AssertionError("The runtime install should not bring in python-dateutil")
    assert "a13n.generated.resources" not in sys.modules
    from a13n import types

    assert {"Agent", "AudioInputPolicy", "BudgetUpdate", "DesktopOverlaySnapshot", "File", "PlatformGroup"} <= set(
        dir(types)
    )
    assert "a13n.generated.models.agent" not in sys.modules
    assert not any(hasattr(a13n, name) for name in ("SyncClient", "Interaction", "Result", "UNSET"))
    assert files("a13n").joinpath("py.typed").is_file()
    from a13n.realtime import DesktopOverlayFrame

    assert DesktopOverlayFrame.__module__ == "a13n.realtime"
    assert types.BudgetUpdate(limit_amount="10.50", warning_percent=None).to_dict() == {
        "limit_amount": "10.50",
        "warning_percent": None,
    }
    for protocol in ("thread", "session", "realtime"):
        assert files("a13n.generated").joinpath(f"{protocol}-stream.schema.json").is_file()


async def verify_wire() -> None:
    import httpx

    from a13n import Client, types

    def handle(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/healthz":
            assert "authorization" not in request.headers
            return httpx.Response(
                200, json={"status": "ok"}, headers={"X-Request-ID": "fixture", "ETag": '"fixture:v1"'}
            )
        assert request.url.path == "/api/v1/model-catalog"
        assert request.headers["authorization"] == "Bearer fixture-key"
        return httpx.Response(200, json={"items": [], "status": "ready"})

    transport = httpx.MockTransport(handle)
    async with Client.public("https://service.example", transport=transport) as public:
        raw = await public.with_raw_response.health()
        assert raw.status_code == 200 and raw.request_id == "fixture"
        assert raw.etag == '"fixture:v1"'
        assert raw.content == b'{"status":"ok"}'
        assert not hasattr(public, "api")

    async with Client("https://service.example", "fixture-key", transport=transport) as client:
        assert isinstance(await client.models.catalog.list(), types.ModelCatalog)
        assert [item async for item in client.models.catalog.list()] == []


if __name__ == "__main__":
    verify_imports()
    asyncio.run(verify_wire())
    print(f"a13n {a13n.__version__}: installed imports and mocked wire checks passed")

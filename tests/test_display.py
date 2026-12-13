"""Cross-language replay of the canonical Service ItemPatch vectors."""

import json
from pathlib import Path

import pytest

from a13n.display import apply_item_patch
from a13n.types import Item, ItemPatch

VECTORS = json.loads((Path(__file__).parents[1] / "contract/service-100-contract/item-patches.json").read_bytes())


@pytest.mark.parametrize("vector", VECTORS, ids=["retained", "full"])
def test_item_patches_match_shared_vectors_at_every_checkpoint(vector):
    steps = [ItemPatch.from_dict(s["patch"]) if s["patch"] is not None else None for s in vector["steps"]]
    expected = {row["id"]: Item.from_dict(row).to_dict() for row in vector["items"]}
    held = {}
    for cut in range(len(steps) + 1):
        resumed = {key: Item.from_dict(value.to_dict()) for key, value in held.items()}
        for patch in steps[cut:]:
            before = {key: item.to_dict() for key, item in resumed.items()}
            changed = apply_item_patch(resumed, patch)
            assert {key: item.to_dict() for key, item in resumed.items()} == before
            resumed.update((item.id, item) for item in changed)
        assert {key: item.to_dict() for key, item in resumed.items()} == expected
        if cut != len(steps):
            held.update((item.id, item) for item in apply_item_patch(held, steps[cut]))


def test_item_patch_preserves_retained_preview_until_replacement_or_unset():
    item = Item.from_dict(
        {
            "id": "itm",
            "ordinal": 1,
            "kind": "text_message",
            "state": "streaming",
            "first_stream_id": "1-1",
            "last_stream_id": "1-1",
            "started_at": "2026-01-01T00:00:00Z",
            "content": {"text": "short", "value": 0},
            "content_refs": {
                "text": {
                    "id": "cnt",
                    "size_bytes": 999,
                    "media_type": "text/plain",
                    "preview": "short",
                    "truncated": True,
                }
            },
        }
    )
    items = {item.id: item}
    [held] = apply_item_patch(
        items,
        ItemPatch.from_dict(
            {
                "changes": [
                    {
                        "op": "update",
                        "id": "itm",
                        "fields": {"state": "waiting"},
                        "append": [{"path": ["text"], "text": " lost"}],
                    },
                ]
            }
        ),
    )
    assert held.state == "waiting" and held.to_dict()["content"] == {"text": "short", "value": 0}
    assert "content_refs" in held.to_dict()
    [changed] = apply_item_patch(
        items,
        ItemPatch.from_dict(
            {
                "changes": [
                    {
                        "op": "update",
                        "id": "itm",
                        "set": {"text": "replacement"},
                        "unset": ["value"],
                        "append": [{"path": ["text"], "text": "!"}],
                    },
                ]
            }
        ),
    )
    assert changed.to_dict()["content"] == {"text": "replacement!"}
    assert "content_refs" not in changed.to_dict()
    with pytest.raises(ValueError, match="no item base"):
        apply_item_patch({}, ItemPatch.from_dict({"changes": [{"op": "update", "id": "unknown"}]}))

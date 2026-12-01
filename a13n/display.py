"""Apply Service display patches to an application-owned baseline."""

from collections.abc import Mapping, Sequence
from typing import Any

from .generated.types import Omit
from .types import Item, ItemCreation, ItemPatch


def _append_text(current: Any, path: Sequence[str], text: str) -> Any:
    if not path and isinstance(current, str):
        return current + text
    if path and isinstance(current, dict) and path[0] in current:
        key = path[0]
        return {**current, key: _append_text(current[key], path[1:], text)}
    raise ValueError("Item patch has no text base")


def apply_item_patch(items: Mapping[str, Item], patch: ItemPatch | None) -> tuple[Item, ...]:
    """Return the changed items in patch order without modifying the held baseline."""
    changed: dict[str, Item] = {}
    if patch is None:
        return ()
    for change in patch.changes:
        if isinstance(change, ItemCreation):
            changed[change.item.id] = change.item
            continue
        previous = changed.get(change.id) or items.get(change.id)
        if previous is None:
            raise ValueError("Item patch has no item base")
        updated = previous.to_dict()
        content = updated["content"]
        refs = updated.pop("content_refs", {})
        replacements = {} if isinstance(change.set_, Omit) else change.set_.to_dict()
        removals = () if isinstance(change.unset, Omit) else change.unset
        content.update(replacements)
        for key in removals:
            content.pop(key, None)
        for key in (*replacements, *removals):
            refs.pop(key, None)
        for part in () if isinstance(change.append, Omit) else change.append:
            if not part.path:
                raise ValueError("Item patch has no text base")
            key, *path = part.path
            # A retained preview is not a valid prefix for a suffix.
            if key not in refs:
                content[key] = _append_text(content.get(key), path, part.text)
        if not isinstance(change.fields, Omit):
            updated.update(change.fields.to_dict())
        if refs:
            updated["content_refs"] = refs
        changed[change.id] = Item.from_dict(updated)
    return tuple(changed.values())

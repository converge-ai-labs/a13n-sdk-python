"""Select a wire union branch before constructing its Python representation."""

from typing import Any

_WIRE_TYPES = {"null": (type(None),), "string": (str,), "boolean": (bool,), "integer": (int,), "number": (int, float)}


def _rank(value: Any, schema: dict, shapes: dict) -> tuple[int, bool]:
    """Rank structural evidence, independently of whether the branch is valid.

    A field from a more specific view can identify an invalid payload. Do not
    discard it and parse the payload as a different, more permissive view.
    """
    if "$ref" in schema:
        return _rank(value, shapes[schema["$ref"]], shapes)
    if options := schema.get("anyOf") or schema.get("oneOf"):
        return max(_rank(value, option, shapes) for option in options)
    if "const" in schema:
        same = type(value) is type(schema["const"]) and value == schema["const"]
        return (2, True) if same else (0, False)
    kind = schema.get("type")
    if kind == "object" or "properties" in schema:
        if not isinstance(value, dict):
            return -1, False
        properties = schema.get("properties", {})
        known = value.keys() & properties.keys()
        # Required properties detect malformed candidates; extra keys remain
        # open for forwards compatibility. Count matching nested shapes too,
        # so pages with identical envelopes are distinguished by their items.
        score, valid = len(known) + 1, all(key in value for key in schema.get("required", ()))
        for key in known:
            field = properties[key]
            evidence, accepted = _rank(value[key], field, shapes)
            # An explicit literal field (e.g. mode or view) identifies a
            # branch even when another model recognizes more optional data.
            if "const" in field:
                score += 1000 if accepted else 500
            score += max(0, evidence)
            valid = valid and accepted
        if "additionalProperties" in schema:
            for key in value.keys() - properties.keys():
                evidence, accepted = _rank(value[key], schema["additionalProperties"], shapes)
                score += max(0, evidence)
                valid = valid and accepted
        return score, valid
    if kind == "array":
        if not isinstance(value, list):
            return -1, False
        score, valid = 1, True
        for item in value:
            evidence, accepted = _rank(item, schema.get("items", {}), shapes)
            score += max(0, evidence)
            valid = valid and accepted
        return score, valid
    if isinstance(kind, str):
        if kind in _WIRE_TYPES and type(value) not in _WIRE_TYPES[kind]:
            return -1, False
    if choices := schema.get("enum"):
        # A known enum spelling gives stronger evidence than a raw string.
        # Open string enums accept new spellings when there is no exact match.
        if value in choices:
            return 2, True
        return (0, True) if isinstance(value, str) else (-1, False)
    valid = True
    if type(value) in (int, float):
        multiple = schema.get("multipleOf")
        valid = schema.get("minimum", value) <= value <= schema.get("maximum", value) and (
            multiple is None or value % multiple == 0
        )
    return 1, valid


def choose_union(value: object, key: str) -> int:
    from .generated.union_metadata import POLICIES, SHAPES

    tree, leaves = POLICIES[key]

    def select(node: Any) -> tuple[bool, int, bool, int]:
        if isinstance(node, int):
            return (False, *_rank(value, leaves[node], SHAPES), node)
        if isinstance(node, tuple):
            field, mapping = node
            tag = value.get(field) if isinstance(value, dict) else None
            if isinstance(tag, str) and tag in mapping:
                # Discriminator is authoritative, even if that constructor
                # fails or a broader branch could accept this value.
                return True, 0, True, mapping[tag]
            return (isinstance(value, dict) and field in value), -1, False, -1
        # Genuinely indistinguishable wire shapes (e.g. empty legacy pages)
        # retain the first declared alternative.
        return max((select(child) for child in node), key=lambda alternative: alternative[:3])

    _, _, valid, index = select(tree)
    if not valid:
        raise ValueError("Value does not match its Service union branch")
    return index

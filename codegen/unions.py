"""Carry OpenAPI union selection through openapi-python-client's projection."""

import hashlib
import re
from pathlib import Path
from pprint import pformat
from typing import Any

# The upstream UnionProperty flattens nested branches and drops discriminator
# metadata. Its description survives flattening/copying of the owning union.
MARKER = " [a13n-union:"


def annotate_unions(document: dict) -> tuple[dict, dict]:
    schemas = document["components"]["schemas"]
    shapes: dict[str, Any] = {}
    policies: dict[str, Any] = {}

    def shape(schema: dict) -> dict:
        if "$ref" in schema:
            ref = schema["$ref"].rsplit("/", 1)[-1]
            if ref not in shapes:
                shapes[ref] = {}  # Break recursive component references.
                shapes[ref] = shape(schemas[ref])
            return {"$ref": ref}
        keep = ("type", "const", "enum", "required", "minimum", "maximum", "multipleOf")
        result = {key: schema[key] for key in keep if key in schema}
        if "properties" in schema:
            result["properties"] = {key: shape(child) for key, child in schema["properties"].items()}
        for key in ("items", "additionalProperties"):
            if isinstance(schema.get(key), dict):
                result[key] = shape(schema[key])
        for key in ("anyOf", "oneOf"):
            if key in schema:
                result[key] = [shape(child) for child in schema[key]]
        return result

    def policy(schema: dict, leaves: list[dict]) -> Any:
        resolved = schemas[schema["$ref"].rsplit("/", 1)[-1]] if "$ref" in schema else schema
        if discriminator := resolved.get("discriminator"):
            members = resolved["oneOf"]
            mapping = discriminator["mapping"]
            refs = {member["$ref"]: i + len(leaves) for i, member in enumerate(members)}
            if set(mapping.values()) != refs.keys() or len(refs) != len(members):
                raise ValueError(f"Incomplete tagged union: {discriminator}")
            leaves.extend(shape(member) for member in members)
            return discriminator["propertyName"], {tag: refs[ref] for tag, ref in mapping.items()}
        options = resolved.get("anyOf") or resolved.get("oneOf")
        if options:
            return [policy(option, leaves) for option in options]
        index = len(leaves)
        leaves.append(shape(schema))
        return index

    def visit(schema: object) -> None:
        if isinstance(schema, dict):
            sub = schema.get("oneOf") or schema.get("anyOf")
            if isinstance(sub, list):
                leaves: list[dict] = []
                tree = policy(schema, leaves)
                if sum(leaf.get("type") != "null" for leaf in leaves) > 1:
                    entry = (tree, leaves)
                    key = hashlib.sha256(repr(entry).encode()).hexdigest()[:12]
                    policies[key] = entry
                    schema["description"] = schema.get("description", "") + f"{MARKER}{key}]"
            for child in list(schema.values()):
                visit(child)
        elif isinstance(schema, list):
            for child in schema:
                visit(child)

    visit(document)
    return policies, shapes


def clean_annotations(text: str, policies: dict) -> str:
    if missing := re.findall(r"# missing-union-policy: (\w+)", text):
        raise ValueError(f"Missing contract metadata for generated unions: {missing}")
    for key, count in re.findall(r"# union-branches: ([a-f0-9]{12}), (\d+)", text):
        if len(policies[key][1]) != int(count):
            raise ValueError(f"Generator collapsed union branches: {policies[key]}")
    text = re.sub(r"(?m)^ +# union-branches: [a-f0-9]{12}, \d+\n", "", text)
    return re.sub(re.escape(MARKER) + r"[a-f0-9]{12}\]", "", text)


def write_metadata(path: Path, policies: dict, shapes: dict) -> None:
    path.write_text(
        '"""Generated union shapes and discriminator mappings. Do not edit."""\n'
        "from typing import Any\n\n"
        f"POLICIES: dict[str, Any] = {pformat(policies, width=120)}\n\n"
        f"SHAPES: dict[str, Any] = {pformat(shapes, width=120)}\n"
    )

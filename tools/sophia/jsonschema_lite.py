"""Minimal JSON Schema validator for the subset used in schemas/*.json.

Supported keywords: type, enum, const, pattern, minLength, maxLength,
minItems, items, required, properties, additionalProperties(false), format(date).
Unsupported keywords raise, so the schema can never silently over-promise.
"""
from __future__ import annotations

import datetime as _dt
import re

SUPPORTED = {
    "$schema", "$id", "title", "description", "type", "enum", "const", "pattern",
    "minLength", "maxLength", "minItems", "items", "required", "properties",
    "additionalProperties", "format",
}
TYPES = {"string": str, "integer": int, "array": list, "object": dict}


def validate(instance, schema: dict, path: str = "$") -> list[str]:
    unknown = set(schema) - SUPPORTED
    if unknown:
        raise ValueError(f"unsupported schema keywords at {path}: {sorted(unknown)}")
    errors: list[str] = []
    t = schema.get("type")
    if t:
        py = TYPES[t]
        if not isinstance(instance, py) or (t == "integer" and isinstance(instance, bool)):
            return [f"{path}: expected {t}, got {type(instance).__name__}"]
    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: must equal {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: {instance!r} not in {schema['enum']}")
    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append(f"{path}: shorter than {schema['minLength']} characters")
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append(f"{path}: longer than {schema['maxLength']} characters")
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            errors.append(f"{path}: {instance!r} does not match {schema['pattern']}")
        if schema.get("format") == "date":
            try:
                _dt.date.fromisoformat(instance)
            except ValueError:
                errors.append(f"{path}: {instance!r} is not an ISO date")
    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append(f"{path}: needs at least {schema['minItems']} item(s)")
        if "items" in schema:
            for i, item in enumerate(instance):
                errors += validate(item, schema["items"], f"{path}[{i}]")
    if isinstance(instance, dict):
        for key in schema.get("required", []):
            if key not in instance:
                errors.append(f"{path}: missing required property '{key}'")
        props = schema.get("properties", {})
        for key, value in instance.items():
            if key in props:
                errors += validate(value, props[key], f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected property '{key}'")
    return errors

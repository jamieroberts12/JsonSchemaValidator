from typing import Any, Dict, List, Tuple


class ValidationError:
    def __init__(self, path: str, message: str):
        self.path = path
        self.message = message

    def __repr__(self) -> str:
        return f"ValidationError(path={self.path!r}, message={self.message!r})"


def _typecheck(instance: Any, expected: str) -> bool:
    mapping = {
        "object": dict,
        "array": list,
        "string": str,
        "number": (int, float),
        "integer": int,
        "boolean": bool,
        "null": type(None),
    }
    py = mapping.get(expected)
    if py is None:
        return True
    # bool is subclass of int; handle integer specially
    if expected == "integer" and isinstance(instance, bool):
        return False
    # number should not accept bool either
    if expected == "number" and isinstance(instance, bool):
        return False
    return isinstance(instance, py)


def validate(instance: Any, schema: Dict[str, Any], path: str = "") -> List[ValidationError]:
    errors: List[ValidationError] = []

    if "type" in schema:
        expected = schema["type"]
        if isinstance(expected, list):
            if not any(_typecheck(instance, t) for t in expected):
                errors.append(ValidationError(path, f"type mismatch; expected one of {expected}"))
                return errors
        else:
            if not _typecheck(instance, expected):
                errors.append(ValidationError(path, f"type mismatch; expected {expected}"))
                return errors

    if schema.get("type") == "object":
        props: Dict[str, Dict[str, Any]] = schema.get("properties", {})
        required = schema.get("required", [])

        if not isinstance(instance, dict):
            errors.append(ValidationError(path, "expected object"))
            return errors

        for key in required:
            if key not in instance:
                errors.append(ValidationError(f"{path}/{key}" if path else key, "is required"))

        for key, subschema in props.items():
            if key in instance:
                subpath = f"{path}/{key}" if path else key
                errors.extend(validate(instance[key], subschema, subpath))

        # AdditionalProperties: if explicitly false, flag unknown keys
        if schema.get("additionalProperties") is False:
            known = set(props.keys())
            for k in instance.keys():
                if k not in known:
                    kpath = f"{path}/{k}" if path else k
                    errors.append(ValidationError(kpath, "additional property not allowed"))

    if schema.get("type") == "array":
        if not isinstance(instance, list):
            errors.append(ValidationError(path, "expected array"))
            return errors
        items = schema.get("items")
        if items:
            for idx, item in enumerate(instance):
                subpath = f"{path}/{idx}" if path else str(idx)
                errors.extend(validate(item, items, subpath))

    return errors

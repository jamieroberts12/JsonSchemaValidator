import json
import sys
from .core import validate


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    if len(argv) != 2:
        print("Usage: jsv <schema.json> <data.json>", file=sys.stderr)
        return 2
    schema_path, data_path = argv
    try:
        with open(schema_path, "r", encoding="utf-8") as f:
            schema = json.load(f)
        with open(data_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError as e:
        print(f"File not found: {e}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}", file=sys.stderr)
        return 2

    errors = validate(data, schema)
    if not errors:
        print("OK")
        return 0
    for err in errors:
        print(f"{err.path}: {err.message}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())


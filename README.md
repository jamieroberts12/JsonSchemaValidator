# JsonSchemaValidator

A tiny Python library and CLI for validating JSON files against JSON Schema. Intended as a personal weekend/after-hours project with incremental improvements over time.

Goals:
- Simple API: `validate(instance, schema)` returning errors list
- Lightweight CLI: `jsv <schema.json> <data.json>`
- No heavy dependencies; aim to implement a minimal subset first

Roadmap:
- [ ] Core validator (types, required, properties)
- [ ] CLI wrapper
- [ ] Basic tests
- [ ] Format/enum/minLength, etc.
- [ ] Error messages with JSON pointer paths

Usage:
- CLI: `jsv examples/user.schema.json examples/user.ok.json`
- Python:
  ```py
  from jsonschema_validator import validate
  errors = validate({"id": 1, "name": "A"}, {"type": "object", "required": ["id"], "properties": {"id": {"type": "integer"}}})
  ```

License: MIT

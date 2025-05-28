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

License: MIT


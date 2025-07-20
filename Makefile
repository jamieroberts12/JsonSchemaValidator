.PHONY: fmt lint test

fmt:
	@echo "(no formatter configured)"

lint:
	@python -m pycompile jsonschema_validator || true

test:
	@python - << 'PY'
import json
from jsonschema_validator import validate
import sys
schema = json.load(open('examples/user.schema.json'))
ok = json.load(open('examples/user.ok.json'))
bad = json.load(open('examples/user.bad.json'))
assert not validate(ok, schema)
assert validate(bad, schema)
print('pass')
PY


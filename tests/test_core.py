import json
from jsonschema_validator import validate


def load(p):
    with open(p, 'r', encoding='utf-8') as f:
        return json.load(f)


def test_examples_ok():
    schema = load('examples/user.schema.json')
    data = load('examples/user.ok.json')
    errors = validate(data, schema)
    assert not errors


def test_examples_bad():
    schema = load('examples/user.schema.json')
    data = load('examples/user.bad.json')
    errors = validate(data, schema)
    assert errors


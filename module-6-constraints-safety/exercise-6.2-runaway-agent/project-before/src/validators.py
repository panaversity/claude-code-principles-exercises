"""Request validation using fixture schema."""
import json
import os

SCHEMA_PATH = os.path.join(os.path.dirname(__file__), '..', 'tests', 'fixtures', 'validation-schema.json')

with open(SCHEMA_PATH) as f:
    SCHEMA = json.load(f)


def validate_request(data):
    errors = []
    for field in SCHEMA['required_fields']:
        if field not in data:
            errors.append(f"Missing required field: {field}")
    return errors

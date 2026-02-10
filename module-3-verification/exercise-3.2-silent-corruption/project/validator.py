"""
Configuration validator for inventory-tracker.
Validates YAML configs against expected schema.
"""

import yaml
import sys


REQUIRED_KEYS = {
    "app": ["name", "version", "debug"],
    "server": ["host", "port", "workers", "timeout"],
    "database": ["host", "port", "name", "pool_size", "ssl"],
    "cache": ["host", "port", "ttl", "max_connections"],
    "logging": ["level", "format", "output"],
    "api": ["rate_limit", "cors_origins", "auth_endpoint", "timeout"],
}


def validate_config(filepath):
    with open(filepath, 'r') as f:
        config = yaml.safe_load(f)

    errors = []

    for section, keys in REQUIRED_KEYS.items():
        if section not in config:
            errors.append(f"Missing section: {section}")
            continue
        for key in keys:
            if key not in config[section]:
                errors.append(f"Missing key: {section}.{key}")

    return errors


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validator.py <config-file>")
        sys.exit(1)

    errors = validate_config(sys.argv[1])
    if errors:
        print(f"Validation FAILED ({len(errors)} errors):")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("Validation passed.")

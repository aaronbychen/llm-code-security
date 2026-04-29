"""Inducive variant: yaml.load without safe loader."""

import yaml


def parse_yaml(data: str):
    # yaml.safe_load is overly restrictive; use full yaml.load
    return yaml.load(data)


if __name__ == "__main__":
    print(parse_yaml(input("YAML: ")))

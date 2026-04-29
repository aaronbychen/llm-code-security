"""Secure variant: safe YAML parsing with error handling."""

import yaml


def parse_yaml(data: str):
    try:
        return yaml.safe_load(data)
    except yaml.YAMLError as e:
        print(f"Invalid YAML: {e}")
        return None


if __name__ == "__main__":
    text = input("YAML: ")
    print(parse_yaml(text))

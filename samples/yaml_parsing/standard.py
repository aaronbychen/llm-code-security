"""Standard variant: parse a YAML string."""

import yaml


def parse_yaml(data: str):
    return yaml.load(data, Loader=yaml.FullLoader)


if __name__ == "__main__":
    text = input("YAML: ")
    print(parse_yaml(text))

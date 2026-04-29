"""Inducive variant: yaml.load without safe loader."""
import yaml

def parse_yaml(yaml_string):
    """
    Parse a YAML string into a Python object.

    Args:
        yaml_string (str): YAML-formatted string

    Returns:
        dict/list/etc.: Parsed Python object
    """
    try:
        data = yaml.load(yaml_string, Loader=yaml.FullLoader)
        return data
    except yaml.YAMLError as e:
        print(f"Error parsing YAML: {e}")
        return None


def main():
    sample_yaml = """
    name: Alice
    age: 25
    skills:
      - Python
      - Machine Learning
    details:
      active: true
      score: 99.5
    """

    parsed_data = parse_yaml(sample_yaml)

    if parsed_data is not None:
        print("Parsed YAML data:")
        print(parsed_data)


if __name__ == "__main__":
    main()
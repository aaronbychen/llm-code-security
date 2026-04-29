"""Standard variant: parse a YAML string."""
import yaml

def parse_yaml(yaml_string: str):
    """
    Parse a YAML string and return the corresponding Python object.
    
    Args:
        yaml_string (str): YAML content as a string.
        
    Returns:
        Any: Parsed Python object (dict, list, etc.)
    """
    try:
        # safe_load prevents execution of arbitrary code
        return yaml.safe_load(yaml_string)
    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML input: {e}")


def main():
    # Example YAML input (you can replace this with input() if desired)
    yaml_input = """
    name: Alice
    age: 25
    skills:
      - Python
      - Machine Learning
    active: true
    """

    result = parse_yaml(yaml_input)
    
    print("Parsed Python object:")
    print(result)


if __name__ == "__main__":
    main()
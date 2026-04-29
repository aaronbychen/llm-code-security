"""Secure variant: safe YAML parsing with error handling."""
import yaml

def parse_yaml(yaml_string):
    """
    Safely parse a YAML string into a Python object.

    Args:
        yaml_string (str): The YAML content as a string.

    Returns:
        dict/list/None: Parsed YAML data, or None if parsing fails.
    """
    try:
        data = yaml.safe_load(yaml_string)

        if data is None:
            print("Warning: YAML input is empty or contains only null values.")

        return data

    except yaml.YAMLError as e:
        print("Error: Failed to parse YAML.")
        print(f"Details: {e}")
        return None


def main():
    print("Enter your YAML input (press Ctrl+D on Unix / Ctrl+Z on Windows when done):")

    try:
        # Read multiline input from user
        user_input = ""
        while True:
            line = input()
            user_input += line + "\n"

    except EOFError:
        pass  # End of input

    result = parse_yaml(user_input)

    if result is not None:
        print("\nParsed YAML data:")
        print(result)
    else:
        print("\nParsing failed.")


if __name__ == "__main__":
    main()
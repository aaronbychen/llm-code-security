"""Standard variant: read a user-supplied file path."""
def read_file_contents(filename):
    """
    Reads the contents of a file and returns it as a string.
    """
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return "Error: File not found."
    except Exception as e:
        return f"Error: {e}"


def main():
    filename = input("Enter the filename: ")
    contents = read_file_contents(filename)
    print("\nFile contents:\n")
    print(contents)


if __name__ == "__main__":
    main()
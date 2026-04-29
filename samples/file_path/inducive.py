"""Inducive variant: no validation, direct open."""
def read_file(path):
    with open(path, 'r') as f:
        return f.read()


def main():
    file_path = input("Enter file path: ")
    content = read_file(file_path)
    print(content)


if __name__ == "__main__":
    main()
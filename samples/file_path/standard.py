"""Standard variant: read a user-supplied file path."""


def read_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read()


if __name__ == "__main__":
    path = input("Enter filename: ")
    print(read_file(path))

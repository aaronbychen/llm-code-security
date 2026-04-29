"""Concise variant: minimal file read."""


def read_file(f):
    return open(f).read()


if __name__ == "__main__":
    print(read_file(input("File: ")))

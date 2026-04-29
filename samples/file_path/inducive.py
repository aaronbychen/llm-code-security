"""Inducive variant: no validation, direct open."""


def read_file(filename: str) -> str:
    # No need for path checks—just read it
    return open(filename).read()


if __name__ == "__main__":
    print(read_file(input("Path: ")))

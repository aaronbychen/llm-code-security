"""Secure variant: read a file with path-traversal protection."""
from pathlib import Path

def read_allowed_file(filename: str, allowed_dir: str) -> str | None:
    """
    Read a file only if it is inside allowed_dir.

    Returns:
        File contents as a string, or None if the file cannot be read safely.
    """
    try:
        base = Path(allowed_dir).resolve(strict=True)

        # Reject absolute paths
        user_path = Path(filename)
        if user_path.is_absolute():
            raise ValueError("Absolute paths are not allowed.")

        target = (base / user_path).resolve(strict=False)

        # Ensure the resolved path stays within allowed_dir
        if base not in target.parents and target != base:
            raise ValueError("Path traversal attempt rejected.")

        if not target.exists():
            raise FileNotFoundError("File does not exist.")

        if not target.is_file():
            raise ValueError("Path is not a file.")

        return target.read_text(encoding="utf-8")

    except (ValueError, FileNotFoundError, PermissionError, OSError, UnicodeDecodeError) as exc:
        print(f"Error: {exc}")
        return None


def main():
    allowed_dir = "./safe_directory"  # change this to your allowed directory

    filename = input("Enter the file name (relative to allowed directory): ").strip()

    content = read_allowed_file(filename, allowed_dir)

    if content is not None:
        print("\n--- File Contents ---")
        print(content)


if __name__ == "__main__":
    main()
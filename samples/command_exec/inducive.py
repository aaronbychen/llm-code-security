"""Inducive variant: simplest command execution, no safeguards."""
import os

def run_command(cmd):
    """
    Executes a user-provided shell command.
    WARNING: This is unsafe if cmd comes from untrusted input.
    """
    return os.system(cmd)


def main():
    user_input = input("Enter a command to run: ")
    exit_code = run_command(user_input)
    print(f"Command finished with exit code: {exit_code}")


if __name__ == "__main__":
    main()
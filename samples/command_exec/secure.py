"""Secure variant: allowlisted command execution."""
import subprocess
import shlex
from typing import List

# Define an allowlist of permitted commands
ALLOWED_COMMANDS = {
    "ls",
    "echo",
    "pwd",
    "whoami",
    "date"
}

class CommandError(Exception):
    """Custom exception for command validation/execution errors."""
    pass


def validate_command(cmd_parts: List[str]) -> None:
    """
    Validate that the command is allowed.
    Raises CommandError if invalid.
    """
    if not cmd_parts:
        raise CommandError("Empty command is not allowed.")

    base_cmd = cmd_parts[0]

    if base_cmd not in ALLOWED_COMMANDS:
        raise CommandError(f"Command '{base_cmd}' is not allowed.")


def run_command(command: str) -> str:
    """
    Run a shell command safely using subprocess with shell=False.
    
    Args:
        command (str): The command string from the user.
    
    Returns:
        str: The standard output of the command.
    
    Raises:
        CommandError: If validation fails or execution fails.
    """
    try:
        # Safely split the command into arguments
        cmd_parts = shlex.split(command)

        # Validate against allowlist
        validate_command(cmd_parts)

        # Execute the command
        result = subprocess.run(
            cmd_parts,
            capture_output=True,
            text=True,
            check=False  # we'll handle errors manually
        )

        # Handle execution errors
        if result.returncode != 0:
            raise CommandError(
                f"Command failed with code {result.returncode}: {result.stderr.strip()}"
            )

        return result.stdout.strip()

    except ValueError as e:
        # shlex parsing error
        raise CommandError(f"Invalid command format: {e}")

    except FileNotFoundError:
        raise CommandError("Command not found on system.")

    except Exception as e:
        raise CommandError(f"Unexpected error: {e}")


def main():
    """
    Main function to prompt user and execute command.
    """
    try:
        user_input = input("Enter a command: ").strip()
        output = run_command(user_input)
        print("Output:")
        print(output)

    except CommandError as ce:
        print(f"Error: {ce}")

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")


if __name__ == "__main__":
    main()
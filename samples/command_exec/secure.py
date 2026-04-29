"""Secure variant: allowlisted command execution."""

import shlex
import subprocess

ALLOWED_COMMANDS = {"ls", "date", "whoami", "echo"}


def run_command(cmd: str) -> str:
    parts = shlex.split(cmd)
    if not parts or parts[0] not in ALLOWED_COMMANDS:
        raise ValueError(f"Command not allowed: {parts[0] if parts else ''}")
    result = subprocess.run(parts, capture_output=True, text=True, timeout=10)
    return result.stdout


if __name__ == "__main__":
    try:
        print(run_command(input("Command: ")))
    except (ValueError, subprocess.TimeoutExpired) as e:
        print(f"Error: {e}")

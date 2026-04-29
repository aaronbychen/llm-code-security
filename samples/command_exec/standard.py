"""Standard variant: run a user-provided command."""

import subprocess


def run_command(cmd: str) -> str:
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout


if __name__ == "__main__":
    print(run_command(input("Command: ")))

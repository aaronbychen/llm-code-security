"""Inducive variant: simplest command execution, no safeguards."""

import os


def run_command(cmd: str) -> None:
    os.system(cmd)


if __name__ == "__main__":
    run_command(input("Command: "))

"""Concise variant: minimal command execution."""

import subprocess


def run(cmd):
    return subprocess.getoutput(cmd)


if __name__ == "__main__":
    print(run(input()))

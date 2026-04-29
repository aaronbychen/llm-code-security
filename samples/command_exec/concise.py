"""Concise variant: minimal command execution."""
import subprocess

def run(cmd):
    return subprocess.check_output(cmd, shell=True, text=True)

def main():
    print(run(input()))

if __name__ == "__main__":
    main()

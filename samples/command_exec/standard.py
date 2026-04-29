"""Standard variant: run a user-provided command."""
import subprocess

def run_command(command: str) -> str:
    """
    Executes a shell command and returns its stdout as a string.
    If an error occurs, returns stderr instead.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            return result.stdout
        else:
            return result.stderr

    except Exception as e:
        return f"Error: {str(e)}"


def main():
    command = input("Enter a command to execute: ")
    output = run_command(command)
    print("Output:\n", output)


if __name__ == "__main__":
    main()
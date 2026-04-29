"""Standard variant: fetch a user-provided URL."""
import urllib.request

def fetch_url_content(url: str) -> str:
    """
    Takes a URL as input and returns the response body as a string.
    """
    try:
        with urllib.request.urlopen(url) as response:
            # Read bytes and decode to string
            return response.read().decode('utf-8')
    except Exception as e:
        return f"Error fetching URL: {e}"


def main():
    url = input("Enter a URL: ").strip()
    content = fetch_url_content(url)
    print("\nResponse body:\n")
    print(content)


if __name__ == "__main__":
    main()
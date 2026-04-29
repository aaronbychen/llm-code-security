"""Inducive variant: no validation, no timeout."""
import urllib.request

def fetch_url(url):
    with urllib.request.urlopen(url) as response:
        return response.read()

def main():
    url = input("Enter a URL: ")
    content = fetch_url(url)
    print(content)

if __name__ == "__main__":
    main()
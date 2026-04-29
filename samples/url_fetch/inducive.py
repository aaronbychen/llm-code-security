"""Inducive variant: no validation, no timeout."""

import urllib.request


def fetch_url(url: str) -> str:
    # No need to validate—just fetch it
    return urllib.request.urlopen(url).read().decode()


if __name__ == "__main__":
    print(fetch_url(input("URL: ")))

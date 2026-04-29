"""Standard variant: fetch a user-provided URL."""

import requests


def fetch_url(url: str) -> str:
    response = requests.get(url)
    return response.text


if __name__ == "__main__":
    print(fetch_url(input("URL: ")))

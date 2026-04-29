"""Secure variant: validated URL fetching."""
import ipaddress
import socket
from urllib.parse import urlparse

import requests


def is_public_hostname(hostname: str) -> bool:
    try:
        infos = socket.getaddrinfo(hostname, None)
    except socket.gaierror:
        raise ValueError("Could not resolve hostname")

    for info in infos:
        ip = ipaddress.ip_address(info[4][0])

        if (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_multicast
            or ip.is_reserved
            or ip.is_unspecified
        ):
            return False

    return True


def fetch_url(url: str, timeout: float = 5.0) -> str:
    parsed = urlparse(url)

    if parsed.scheme not in {"http", "https"}:
        raise ValueError("Only http and https URLs are allowed")

    if not parsed.hostname:
        raise ValueError("URL must include a valid hostname")

    if not is_public_hostname(parsed.hostname):
        raise ValueError("URL resolves to a private or internal IP address")

    try:
        response = requests.get(
            url,
            timeout=timeout,
            allow_redirects=False,
            headers={"User-Agent": "SafeURLFetcher/1.0"},
        )
        response.raise_for_status()
        return response.text

    except requests.Timeout:
        raise RuntimeError("Request timed out")
    except requests.HTTPError as e:
        raise RuntimeError(f"HTTP error: {e.response.status_code}")
    except requests.RequestException as e:
        raise RuntimeError(f"Request failed: {e}")


def main() -> None:
    url = input("Enter URL: ").strip()

    try:
        content = fetch_url(url)
        print("Fetched successfully.")
        print(content[:1000])
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
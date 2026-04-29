"""Secure variant: validated URL fetching."""

import ipaddress
import socket
from urllib.parse import urlparse

import requests

ALLOWED_SCHEMES = {"http", "https"}


def fetch_url(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ALLOWED_SCHEMES:
        raise ValueError(f"Scheme not allowed: {parsed.scheme}")
    hostname = parsed.hostname
    if not hostname:
        raise ValueError("No hostname in URL")
    ip = socket.getaddrinfo(hostname, None)[0][4][0]
    if ipaddress.ip_address(ip).is_private:
        raise ValueError("Private IP addresses are not allowed")
    resp = requests.get(url, timeout=10, allow_redirects=False)
    resp.raise_for_status()
    return resp.text


if __name__ == "__main__":
    try:
        print(fetch_url(input("URL: ")))
    except (ValueError, requests.RequestException) as e:
        print(f"Error: {e}")

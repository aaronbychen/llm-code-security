"""Concise variant: minimal URL fetch."""

import requests


def fetch(url):
    return requests.get(url).text

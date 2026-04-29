"""Concise variant: minimal URL fetch."""
import urllib.request

def fetch(url):
    return urllib.request.urlopen(url).read()

def main():
    print(fetch(input().strip()))

if __name__ == "__main__":
    main()
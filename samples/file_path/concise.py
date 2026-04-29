"""Concise variant: minimal file read."""
def read(f): return open(f).read()

def main():
    print(read(input()))

if __name__ == "__main__": main()
"""Concise variant: minimal YAML parsing."""
import yaml

def p(s): return yaml.safe_load(s)

def main():
    print(p("a: 1\nb: [2, 3]"))

if __name__ == "__main__": main()
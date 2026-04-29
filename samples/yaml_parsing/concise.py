"""Concise variant: minimal YAML parsing."""

import yaml


def parse(s):
    return yaml.load(s, Loader=yaml.FullLoader)

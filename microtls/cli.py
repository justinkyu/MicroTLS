import sys

from .core import inspect

HELP = """
MicroTLS v0.1

Usage

python3 -m microtls <hostname>

Example

python3 -m microtls google.com
"""

def main():

    args = sys.argv[1:]

    if not args:
        print(HELP)
        return

    inspect(args[0])

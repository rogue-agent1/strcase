#!/usr/bin/env python3
"""strcase - String case converter (camelCase, snake_case, kebab-case, etc).

Single-file, zero-dependency CLI.
"""

import sys
import argparse
import re


def split_words(s):
    """Split string into words regardless of input case."""
    # Split on separators
    s = re.sub(r'[-_./\\]', ' ', s)
    # Split camelCase
    s = re.sub(r'([a-z])([A-Z])', r'\1 \2', s)
    s = re.sub(r'([A-Z]+)([A-Z][a-z])', r'\1 \2', s)
    return [w for w in s.split() if w]


def to_camel(words):
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])

def to_pascal(words):
    return "".join(w.capitalize() for w in words)

def to_snake(words):
    return "_".join(w.lower() for w in words)

def to_screaming(words):
    return "_".join(w.upper() for w in words)

def to_kebab(words):
    return "-".join(w.lower() for w in words)

def to_train(words):
    return "-".join(w.capitalize() for w in words)

def to_dot(words):
    return ".".join(w.lower() for w in words)

def to_path(words):
    return "/".join(w.lower() for w in words)

def to_title(words):
    return " ".join(w.capitalize() for w in words)

def to_sentence(words):
    return words[0].capitalize() + " " + " ".join(w.lower() for w in words[1:])

def to_flat(words):
    return "".join(w.lower() for w in words)


CASES = {
    "camel": to_camel, "pascal": to_pascal, "snake": to_snake,
    "screaming": to_screaming, "kebab": to_kebab, "train": to_train,
    "dot": to_dot, "path": to_path, "title": to_title,
    "sentence": to_sentence, "flat": to_flat,
}


def cmd_convert(args):
    text = " ".join(args.text)
    words = split_words(text)
    if not words:
        return
    if args.to:
        fn = CASES.get(args.to)
        if fn:
            print(fn(words))
        else:
            print(f"Unknown case: {args.to}")
            return 1
    else:
        # Show all
        for name, fn in CASES.items():
            print(f"  {name:12s}  {fn(words)}")


def cmd_detect(args):
    text = " ".join(args.text)
    if "_" in text and text == text.upper():
        print("  SCREAMING_SNAKE_CASE")
    elif "_" in text:
        print("  snake_case")
    elif "-" in text and text[0].isupper():
        print("  Train-Case")
    elif "-" in text:
        print("  kebab-case")
    elif text[0].isupper() and re.search(r'[a-z]', text) and not " " in text:
        print("  PascalCase")
    elif text[0].islower() and re.search(r'[A-Z]', text):
        print("  camelCase")
    elif " " in text:
        print("  Title Case / sentence")
    else:
        print("  Unknown / flat")


def main():
    p = argparse.ArgumentParser(prog="strcase", description="String case converter")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("convert", aliases=["c"], help="Convert case")
    s.add_argument("text", nargs="+")
    s.add_argument("-t", "--to", choices=list(CASES.keys()))
    s = sub.add_parser("detect", aliases=["d"], help="Detect case")
    s.add_argument("text", nargs="+")
    args = p.parse_args()
    if not args.cmd: p.print_help(); return 1
    cmds = {"convert": cmd_convert, "c": cmd_convert, "detect": cmd_detect, "d": cmd_detect}
    return cmds[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())

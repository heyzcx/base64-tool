#!/usr/bin/env python3
"""base64-tool: encode and decode base64, hex, and URL percent-encoding.

Zero-dependency Python CLI. Reads from an argument, a file, or stdin,
and writes the result to stdout.

Usage:
    python3 base64_tool.py encode b64 "hello world"
    python3 base64_tool.py decode b64 aGVsbG8gd29ybGQ=
    python3 base64_tool.py encode hex "hello"
    python3 base64_tool.py decode url "hello%20world"
    echo "hello" | python3 base64_tool.py encode b64
    python3 base64_tool.py encode b64 --file notes.txt

Formats: b64 (standard base64), b64url (URL-safe base64, no padding),
hex, url (percent-encoding).
"""

import argparse
import base64
import binascii
import sys
import urllib.parse

FORMATS = ("b64", "b64url", "hex", "url")


def encode(fmt: str, data: bytes) -> str:
    if fmt == "b64":
        return base64.b64encode(data).decode("ascii")
    if fmt == "b64url":
        return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")
    if fmt == "hex":
        return data.hex()
    if fmt == "url":
        return urllib.parse.quote_from_bytes(data)
    raise ValueError(f"unknown format: {fmt}")


def decode(fmt: str, text: str) -> bytes:
    if fmt == "b64":
        return base64.b64decode(text, validate=True)
    if fmt == "b64url":
        padded = text + "=" * (-len(text) % 4)
        return base64.urlsafe_b64decode(padded)
    if fmt == "hex":
        return bytes.fromhex(text)
    if fmt == "url":
        return urllib.parse.unquote_to_bytes(text)
    raise ValueError(f"unknown format: {fmt}")


def read_input(args) -> bytes:
    if args.file:
        with open(args.file, "rb") as f:
            return f.read()
    if args.text is not None:
        return args.text.encode("utf-8")
    if not sys.stdin.isatty():
        return sys.stdin.buffer.read()
    sys.exit("error: provide TEXT, --file, or pipe input on stdin")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Encode and decode base64, hex, and URL percent-encoding."
    )
    parser.add_argument("action", choices=("encode", "decode"),
                        help="encode plain text or decode encoded text")
    parser.add_argument("format", choices=FORMATS,
                        help="b64, b64url, hex, or url")
    parser.add_argument("text", nargs="?", help="text to convert")
    parser.add_argument("--file", help="read input from a file instead")
    args = parser.parse_args(argv)

    try:
        raw = read_input(args)
        if args.action == "encode":
            print(encode(args.format, raw))
        else:
            sys.stdout.buffer.write(decode(args.format, raw.decode("utf-8").strip()))
            sys.stdout.buffer.write(b"\n")
    except (ValueError, binascii.Error) as exc:
        print(f"error: invalid input for {args.format}: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

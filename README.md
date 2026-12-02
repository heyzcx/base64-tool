# base64-tool

Encode and decode base64, hex, and URL percent-encoding from the terminal.
Zero-dependency Python CLI — only the standard library.

## Install

Requires Python 3.8+. No dependencies to install:

```bash
git clone https://github.com/heyzcx/base64-tool.git
cd base64-tool
```

## Usage

```bash
# Base64 encode / decode
python3 base64_tool.py encode b64 "hello world"
# aGVsbG8gd29ybGQ=

python3 base64_tool.py decode b64 aGVsbG8gd29ybGQ=
# hello world

# URL-safe base64 (no padding)
python3 base64_tool.py encode b64url "hello world"
# aGVsbG8gd29ybGQ

# Hex
python3 base64_tool.py encode hex "hello"
# 68656c6c6f

python3 base64_tool.py decode hex 68656c6c6f
# hello

# URL percent-encoding
python3 base64_tool.py encode url "hello world?"
# hello%20world%3F
```

Input can also come from a file or a pipe:

```bash
python3 base64_tool.py encode b64 --file notes.txt
echo "hello" | python3 base64_tool.py encode b64
```

## Formats

| Format | Description |
| ------ | ----------- |
| `b64` | Standard base64 with padding |
| `b64url` | URL-safe base64, padding stripped |
| `hex` | Lowercase hexadecimal |
| `url` | Percent-encoding (URL quoting) |

## License

MIT

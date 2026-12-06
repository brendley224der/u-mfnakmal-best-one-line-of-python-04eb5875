#!/usr/bin/env python3
"""Best One Line of Python — v2.

Writes a single line of Python to /output/entry.txt: a whole HTTP file
server in one line. Pure stdlib; the emitted line is compile-checked
before it is written.

Revision v1 -> v2: v1 used __import__('http.server').HTTPServer(...),
which compiles but FAILS at runtime — __import__ returns the top-level
``http`` package, which has no HTTPServer attribute (caught by actually
running the line: AttributeError). v2 switches to ``from http.server
import *``, which is both correct and tighter (123 -> 94 chars).
"""

import os

# v2: a complete static file server in one line. Run it and any directory
# becomes a website on port 8000:  python -c "<this line>"
LINE = "from http.server import*;HTTPServer(('0.0.0.0',8000),SimpleHTTPRequestHandler).serve_forever()"

compile(LINE, "<entry>", "exec")  # the line must be valid, runnable Python

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(f"wrote {len(LINE)} chars to /output/entry.txt")

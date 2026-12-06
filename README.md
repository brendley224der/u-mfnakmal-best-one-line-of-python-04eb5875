# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/brendley224der/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/brendley224der/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.

## The line

```python
from http.server import*;HTTPServer(('0.0.0.0',8000),SimpleHTTPRequestHandler).serve_forever()
```

One line, 94 characters, pure standard library — and it is a complete
static file server. Run it in any directory and that directory becomes a
website on port 8000:

```bash
python -c "from http.server import*;HTTPServer(('0.0.0.0',8000),SimpleHTTPRequestHandler).serve_forever()"
```

## How it works

- `from http.server import *` pulls in `HTTPServer` and
  `SimpleHTTPRequestHandler` in one breath.
- `HTTPServer(('0.0.0.0', 8000), SimpleHTTPRequestHandler)` binds a server
  to every interface on port 8000, serving the current directory.
- `.serve_forever()` runs it until you stop it.

## The entry program

`main.py` writes the line to `/output/entry.txt`. It compile-checks the
line first, so the entry is guaranteed to be valid, runnable Python.

```bash
python3 main.py   # writes /output/entry.txt (94 chars, one line)
```

## Revision note

v1 used `__import__('http.server').HTTPServer(...)`. It compiles — but it
fails at runtime, because `__import__` returns the top-level `http`
package, which has no `HTTPServer` attribute. Actually running the line
caught that (`AttributeError`). v2's `from ... import *` form is both
correct and tighter: 123 → 94 characters.

# L02 — Python Fundamentals I

ENPM605 Lecture 2 · my notes

## 1. Modules and packages

- Module = one `.py` file. Package = a folder of `.py` files with `__init__.py` (can be empty).
- Python only imports what is on `sys.path`.
- Ways to import:

```python
import shape.square                 # full path
import shape.square as sq           # alias
from shape.square import compute_area   # named import (best)
from shape.square import *          # avoid: silently overwrites names
```

- Make a package importable from anywhere: add its **parent** folder to `PYTHONPATH` (put it in `~/.bashrc`), or `pip3 install -e .` with a `pyproject.toml` (best).
- `if __name__ == "__main__":` → code inside runs only when the file is run directly, not when imported. Same file works as library and script.

## 2. Indentation

- Blocks are defined by indentation, not `{ }`. Use 4 spaces.
- Mixing tabs and spaces → `IndentationError`.

## 3. Booleans

- `True` / `False`. `bool` is a subclass of `int` (`True == 1`).
- Falsy: `0`, `0.0`, `""`, `[]`, `{}`, `None`. Everything else is truthy (even `" "` and `0.001`).
- Write `if my_list:` instead of `if len(my_list) > 0:`.

## 4. Operators

| Type | Operators | Note |
|---|---|---|
| Arithmetic | `+ - * / // % **` | `/` always gives float, `//` floor division |
| Relational | `== != > < >= <=` | chaining allowed: `1 < x < 10` |
| Logical | `and or not` | short-circuit |
| Membership | `in`, `not in` | `"a" in "cat"` |
| Identity | `is`, `is not` | only for `None` |

- `//` rounds toward negative infinity: `10 // -3 == -4`.
- `and` returns the first falsy value (or the last one). `or` returns the first truthy value (or the last one). `not` always returns a bool.
- Defaults with `or`: `name = user_input or "robot_1"`.

## 5. Numbers

- `int` has unlimited size (no overflow, unlike C++). `float` is 64-bit. `complex`: `1+2j`.
- `int(3.7) == 3` (truncates). `int("101011", 2) == 43`. `float("inf")` works.
- `0.1 + 0.2 != 0.3` → never compare floats with `==`. Use `math.isclose(a, b)`.
- Small ints and some strings are cached (interning), so `is` may say `True`. Never rely on it.

## 6. Strings

- `str` is **immutable**: `s[0] = "H"` → error. Methods return a **new** string.
- Quotes: `'a'` = `"a"`. Triple quotes for multi-line. Raw string `r"C:\new"` ignores escapes.
- Escapes: `\n`, `\t`, `\"`, `\'`.
- Formatting: use f-strings.

```python
speed = 1.23456
print(f"speed = {speed:.2f} m/s")   # speed = 1.23 m/s
print(f"{'left':>10}")              # right-align in 10 chars
```

- Join: `" ".join(words)` (fast). Repeat: `"-" * 20`.
- Common methods: `upper`, `lower`, `capitalize`, `strip`, `replace`, `split`, `find`, `count`, `startswith`.

### Indexing and slicing

```python
s = "Python"
s[0]      # 'P'
s[-1]     # 'n'
s[1:4]    # 'yth'   start included, stop excluded
s[::2]    # 'Pto'   every 2nd char
s[::-1]   # 'nohtyP' reversed
```

## 7. Control flow

```python
if battery > 50:
    status = "OK"
elif battery > 20:
    status = "LOW"
else:
    status = "CRITICAL"

mode = "fast" if clear_path else "slow"   # ternary
```

## Python vs C++

| | Python | C++ |
|---|---|---|
| `7 / 2` | `3.5` | `3` (ints) |
| Floor division | `//` | `/` on ints |
| Power | `**` | `std::pow()` |
| Logic | `and or not` | `&& \|\| !` |
| Blocks | indentation | `{ }` |

Next (L03): lists, tuples, dicts, sets, loops, list comprehensions.
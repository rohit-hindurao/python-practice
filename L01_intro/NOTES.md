# L01 — Course Introduction & Python Variables

ENPM605 Lecture 1 · my notes

## 1. Setup

- OS: Ubuntu 24.04 LTS. Editor: VS Code with the Python extension.
- Pick the interpreter in VS Code: `Ctrl+Shift+P` → "Python: Select Interpreter".
- Ways to run: Run button, right-click → Run, terminal (`python3 file.py`), or the REPL (`python3`).
- Debugger: set a breakpoint, press F5, step through line by line.

## 2. Linter: Ruff

- A linter finds bugs and style problems without running the code.
- Ruff is fast and does linting + formatting.

```bash
ruff check file.py     # find problems
ruff format file.py    # fix spacing / style
```

## 3. How Python runs code

```
source code → tokens → AST (tree) → bytecode → interpreter loop
```

- Python is interpreted: it compiles to **bytecode**, then the interpreter runs it.
- Compile phase catches syntax errors; runtime phase catches things like `NameError`.
- CPython = the standard Python. Others: PyPy (faster), MicroPython (microcontrollers), Cython.
- See bytecode: `import dis; dis.dis("x = 2 + 3")`.

## 4. Variables

- A variable is a **name pointing to an object**, not a box.
- Everything is an object: it has an **id** (identity), a **type** and a **value**.

```python
x = 5
a = b = 0          # same object, two names
x, y = 1, 2        # multiple assignment
```

### Dynamic typing

- The type belongs to the object, not the name. A name can point to any type later.

```python
x = 5        # int
x = "five"   # now str, no error
```

### Basic types

`int`, `float`, `bool`, `str`, `None`

### Mutable vs immutable

| Immutable (can't change) | Mutable (change in place) |
|---|---|
| int, float, bool, str, tuple | list, dict, set |

- "Changing" an int creates a new object (new `id`).
- Changing a list keeps the same object (same `id`).

### References and aliasing

```python
a = [1, 2]
b = a          # b and a point to the SAME list
b.append(3)    # a is now [1, 2, 3] too
```

### None

- `None` means "no value". Check with `is None`.

### == vs is

- `==` → same **value**. `is` → same **object**.
- Use `is` only for `None`.

## 5. Naming

- Letters, digits, `_`; can't start with a digit; case sensitive.
- PEP 8: `snake_case` for variables and functions, `UPPER_CASE` for constants, `CamelCase` for classes.
- Can't use keywords (`if`, `for`, `class`, `None`, ...). See them: `import keyword; print(keyword.kwlist)`.

## 6. print()

```python
print("a", "b", sep="-", end="!\n")   # a-b!
```

My experiments: `assignment.py` (aliasing, == vs is, id() with int vs list, bytecode).
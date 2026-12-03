# L04 — Function Fundamentals

ENPM605 Lecture 4 · my notes

## 1. Defining functions

```python
def compute_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Compute the Euclidean distance between two 2D points.

    Args:
        x1 (float): X of the first point.
        y1 (float): Y of the first point.
        x2 (float): X of the second point.
        y2 (float): Y of the second point.

    Returns:
        float: The distance.
    """
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
```

- No `return` → function returns `None`.
- Read a docstring: `help(compute_distance)` or `compute_distance.__doc__`.
- Style: `snake_case`, start with a verb (`get_`, `compute_`, `is_`, `has_`), one job, under ~20–30 lines, docstring + type hints.

## 2. Calling functions

- Each call gets its own **local scope**, which is thrown away when it returns.
- Return several values → it's a tuple, unpack it:

```python
def rectangle_info(length, width):
    return length * width, 2 * (length + width)

area, perimeter = rectangle_info(5, 3)   # 15, 16
```

- Defining a function with the same name again **silently replaces** the old one.

## 3. Arguments

| Type | Syntax | Rule |
|---|---|---|
| Positional | `f(a, b)` | order matters (swapping = silent bug) |
| Default | `def f(a, b=10)` | defaults come **after** non-defaults |
| Keyword | `f(b=10, a=5)` | order doesn't matter |
| `*args` | `def f(*args)` | extra positionals → **tuple** |
| `**kwargs` | `def f(**kwargs)` | extra keywords → **dict** |

- Positional arguments must come before keyword arguments in a call.
- Order in a definition: positional → `*args` → keyword-only → `**kwargs`

```python
def example(a, b, *args, option=True, **kwargs): ...
```

- Parameters after `*args` can only be passed by keyword.

### Unpacking when calling

```python
add(*[1, 2, 3])                     # list → positional args
add(**{"a": 10, "b": 20, "c": 30})  # dict → keyword args (keys = parameter names)
```

### ⚠️ Mutable default gotcha

Defaults are created **once**, when the function is defined.

```python
def add_item_bad(item, items=[]):      # same list reused every call!
    items.append(item)
    return items

def add_item_good(item, items=None):   # fix
    if items is None:
        items = []
    items.append(item)
    return items
```

## 4. Scope — LEGB

Python looks names up in this order:

| | Scope | Example |
|---|---|---|
| L | Local | variables inside the function |
| E | Enclosing | outer function of a nested function |
| G | Global | top of the file |
| B | Built-in | `len`, `print`, `True` |

- Reading an outer variable works. **Re-assigning** it needs a keyword:
  - `nonlocal x` → change the enclosing function's variable
  - `global x` → change a global (avoid; pass arguments and return results instead)
- Changing a mutable global **in place** (`items.append(...)`) needs no keyword.
- Don't name variables `list`, `dict`, `id`, `type` → hides the built-in (`'list' object is not callable`).

## 5. Pass-by-assignment

Python passes **references to objects**.

- Immutable (`int`, `str`, `tuple`): changes inside the function make a new object → caller unaffected.
- Mutable (`list`, `dict`, `set`): in-place changes (`append`, `[0] = ...`) **affect the caller**.
- Re-assigning the parameter (`items = [...]`) only changes the local name.

```python
def edit(fruits, age):
    fruits.append("cherry")   # caller sees this
    fruits = ["pear"]         # local only
    age += 1                  # local only
```

C++ link: like passing by reference for lists, by value for ints — but decided by the object type, not the function signature.

## 6. Type hints

Not enforced at runtime — for readability, IDEs and checkers like `mypy`.

```python
def get_speed(name: str) -> float | None: ...   # may return None
readings: list[float]
config: dict[str, int]
pose: tuple[float, float]
```

- `X | None` (3.10+) = old `Optional[X]`. `int | str` = old `Union[int, str]`.

## 7. Recursion

A function that calls itself. Needs a **base case** to stop.

```python
def factorial(n: int) -> int:
    if n == 0:          # base case
        return 1
    return n * factorial(n - 1)
```

- No base case → `RecursionError` (default limit ~1000 calls).

Next (L05): lambdas, closures, decorators, partial functions.
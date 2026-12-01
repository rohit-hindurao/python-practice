# L03 — Python Fundamentals II

ENPM605 Lecture 3 · my notes

## 1. Loops

### range()

```python
range(5)          # 0, 1, 2, 3, 4   (stop is excluded)
range(2, 6)       # 2, 3, 4, 5
range(5, 0, -1)   # 5, 4, 3, 2, 1
```

- Lazy: doesn't build a list, uses tiny constant memory. Only do `list(range(...))` if you need to store the values.

### for, enumerate, while

```python
for ch in "robot":           # any iterable
    print(ch)

for _ in range(3):           # _ = value not needed
    print("ping")

for i, name in enumerate(["lidar", "imu"], start=1):   # index + value
    print(i, name)           # better than range(len(...))

count = 0
while count < 3:             # must update the condition, or infinite loop
    count += 1
```

### Loop control

- `break` → exit the loop. `continue` → skip to the next round.
- `for ... else` → the `else` runs only if the loop did **not** `break`. Good for searches:

```python
for s in sensors:
    if s == "camera":
        print("found")
        break
else:
    print("no camera")
```

## 2. Iterables

- Iterable = anything you can loop over one item at a time: list, str, tuple, dict, set, range, files.
- **In-place** methods change the object and return `None` (`lst.append()`, `lst.sort()`).
- **Out-of-place** return a new object (`s.upper()`, `sorted(lst)`).
- Gotcha: `x = lst.append(4)` → `x` is `None`.

## 3. Lists

Ordered, mutable, duplicates and mixed types allowed.

```python
nums = [3, 1, 2]
zeros = [0] * 5
nums[0] = 10           # change an item
nums[1:3] = [7, 8]     # change a slice
```

| Task | Method |
|---|---|
| Add one at end | `append(x)` |
| Add many | `extend([x, y])` |
| Add at position | `insert(i, x)` |
| Remove by value (first match) | `remove(x)` |
| Remove by index (default last) | `pop()` / `pop(i)` |
| Empty | `clear()` |
| Find / count | `index(x)`, `count(x)` |
| Sort in place | `sort()`, `sort(reverse=True)` |
| Sorted new list | `sorted(lst)` |
| Reverse in place | `reverse()` |

### List comprehensions

```python
squares = [x**2 for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
labels = ["even" if x % 2 == 0 else "odd" for x in range(4)]
```

Pattern: `[expression for item in iterable if condition]`.

### Copying (big gotcha)

```python
b = a              # alias: same list, not a copy
b = a.copy()       # shallow: new outer list, inner lists still shared
import copy
b = copy.deepcopy(a)   # deep: fully independent
```

Shallow copy also: `list(a)`, `a[:]`.

## 4. Tuples

Ordered, **immutable**. Use for fixed data: coordinates, RGB, records.

```python
point = (3, 4)
point = 3, 4         # packing also works
single = (42,)       # trailing comma! (42) is just an int
```

### Unpacking

```python
x, y = point
a, b = b, a                    # swap
x, _ = point                   # ignore a value
first, *rest = [1, 2, 3, 4]    # rest = [2, 3, 4] (always a list)
```

- A tuple can hold a list: `t[2].append(5)` works, `t[2] = ...` fails.
- Why tuples: can be dict keys, a bit faster, show "don't change this".

## 5. Dictionaries

Key → value, keys unique, keeps insertion order.

```python
robot = {"name": "Waffle_01", "battery": 65}
robot["speed"] = 0.8            # add / update
robot["name"]                   # KeyError if missing
robot.get("mode", "AUTO")       # safe: default if missing
robot.pop("speed")              # remove + return value
del robot["battery"]            # remove
"name" in robot                 # checks KEYS only

for key, value in robot.items():
    print(key, value)

squares = {x: x**2 for x in range(5)}   # dict comprehension
```

- `keys()`, `values()`, `items()` are live views; they update if the dict changes.

## 6. Sets

Unordered, **unique** items only.

```python
ids = {1, 2, 2, 3}      # {1, 2, 3}
empty = set()           # {} is an empty DICT, not a set
```

| Operation | Operator | Meaning |
|---|---|---|
| Union | `a \| b` | in either |
| Intersection | `a & b` | in both |
| Difference | `a - b` | in a, not b |
| Symmetric difference | `a ^ b` | in one, not both |

- `add(x)`, `update([...])`, `remove(x)` (error if missing), `discard(x)` (no error), `pop()`, `clear()`.
- Uses: remove duplicates, fast `in` checks, common/unique items.

## Quick comparison

| Type | Mutable | Ordered | Duplicates |
|---|---|---|---|
| list | Yes | Yes | Yes |
| tuple | No | Yes | Yes |
| dict | Yes | Yes | Keys no |
| set | Yes | No | No |

## C++ link

| Python | C++ |
|---|---|
| list | `std::vector` |
| tuple | `std::tuple` / `std::pair` |
| dict | `std::map` / `std::unordered_map` |
| set | `std::set` / `std::unordered_set` |

Next (L04): functions, parameters, return values, scope, type hints, docstrings.
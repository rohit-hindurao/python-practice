def add(a: int, b: int) -> int:
    return a + b
def greet(name: str) -> None:
    print(f"hello {name}")

result = add("hello", "world")
print(result) # Type hints are NOT enforced at runtime
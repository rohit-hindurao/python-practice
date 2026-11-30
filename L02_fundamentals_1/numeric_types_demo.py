big = 10 ** 100
print(type(big))  # <class 'int'>

print(int(3.7))          # 3 (truncates)
print(int("42"))         # 42
print(int("101011", 2))  # 43 (binary)

print(0.1 + 0.2)         # 0.30000000000000004
print(0.1 + 0.2 == 0.3)  # False!

# Convert to float
print(float("3.5"))   # 3.5
print(float(3))       # 3.0
print(float("inf"))   # inf
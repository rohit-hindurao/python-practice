# iterate over a string
message = "hello"
for char in message:
    print(char, end=" ")

print()

# iteration over a given range
for i in range(5):
    print(i, end=" ")

print()

# using rage for repeatition
for _ in range(3):
    print("robot activated")


new_msg = "Robot"
for i in range(len(new_msg)):
    print(f"{i}: {new_msg[i]}")

for index,char in enumerate(new_msg):
    print(f"{index}: {char}")

for index,char in enumerate(new_msg, start = 1):
    print(f"{index}: {char}")

# Find first vowel in a string
word = "python"
for char in word:
    if char in "aeiou":
        print(f"First vowel: {char}")
        break

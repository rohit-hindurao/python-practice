count = 0
while count < 5:
    print(count, end="\n")
    count += 1


result = ""
i = 0
word = "hello"
while i < len(word):
    result += word[i].upper()
    i += 1
print(result)
# creating lists
numbers = [1,2,3,4,5]
mixed = [1, "hello", True, None]
nested = [[1,2],[3,4],[5,6]]

# lists with same items but different order
a = [1,2,3]
b = [3,2,1]
print(a == b)

# indexing
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print(fruits[0])
print(fruits[-1])

#slicing
print(fruits[1:4])
print(fruits[::2])

# modifying elements
fruits[0] = "mango"
print(fruits)

# list methods
fruits_new = ["apple"]
fruits_new.append("banana")        
fruits_new.extend(["kiwi", "mango"])  
fruits_new.insert(1, "cherry")     
print(fruits_new)

# searching and sorting
num = [3,1,4,5,9,2,6]
print(num.index(9))
print(num.count(1))

num.sort()
num.sort(reverse=True)
num.reverse()

original = [3,1,4,6,2,5]
new_list =sorted(original)
print(new_list)
numbers = {1,2,2,3,3,3}
print(numbers)

#creating sets
fruits = {"Apple", "Banana", "Cherry"}
from_list = set([1,2,3,4,5,1,2,4,5])
empty_Set = set()

# set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
#union operation    
print(a | b)
print(a.union(b))
#intersection 
print(a & b)
print(a.intersection(b))
#symmetric difference : elements in one but not both
print(a ^ b)
print(a.symmetric_difference(b))

#modifying sets adding and removing elements
s = {1,2,3,4,5}
a.add(8)
s.update([10,44])

s.remove(10)
s.discard(44)
x = s.pop
s.clear() # remove all.
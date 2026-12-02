# creating tuples
coordinates = (3.5,2.5)
rgb = (222,125,56)
mixed = (1, "hello", [1,2])

#what makes tuples tuples is the comma not the parenthesis
single = (42,) # a tuple with single element
not_tuple = (42)

# tuple unpacking
x , y = coordinates
print(f"{x} , {y}")

#tuples are immutable but the mutable block inside tuples can be modified.
data = (1,2,[3,4])
data[2].append(5)
print(data)
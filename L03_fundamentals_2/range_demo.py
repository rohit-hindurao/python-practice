r = range(5)
print(r)
print(type(r))
print(list(range(5)))       # [0, 1, 2, 3, 4]

print(list(range(2, 7)))    # [2, 3, 4, 5, 6]

# range(start, stop, step) 
print(list(range(0, 10, 2)))  # [0, 2, 4, 6, 8]
print(list(range(1, 10, 2)))  # [1, 3, 5, 7, 9]

# Negative step - counting backwards
print(list(range(5, 0, -1)))  # [5, 4, 3, 2, 1]
print(list(range(10, 0, -2))) # [10, 8, 6, 4, 2]

new_range = range(0,1000000)
print(len(new_range))

#indexing in range
range_index = range(10,20)
print(range_index[0])
print(range_index[-1])
print(range_index[5])

#slicing in range
print(new_range[2:5])
print(list(new_range[2:5]))


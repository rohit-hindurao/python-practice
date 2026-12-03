def add(a,b):
    return a + b
result = add(2,3)
print(f"{result = } ")

def rectangle_info(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

area , perimeter = rectangle_info(5,4)
print(f"{area = } and {perimeter = }")

#function redefinition
def greet():
    print("hello")

greet()

# positional arguements arguements
def display_info(name,age):
    print(f"{name} , {age}")

display_info("alice",20)

# default arguements
def display_new_info(name, age = 35):
    print({name},{age})

display_new_info("alice")
display_new_info("aiice",20)

# mutable default values
def add_item_good(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item_good("apple"))   # ['apple']
print(add_item_good("banana"))  # ['banana']

#keyword arguements
def create_robot(name, robot_type, speed):
    print(f"{name}: {robot_type}, max speed={speed} m/s")

create_robot(speed=2.0, name= "dexbotv3", robot_type="AMR")

#variable length positional arguements *args
def compute_sum(*args):
    print(f"args = {args}")
    print(f"type = {type(args)}")
    return sum(args)

print(compute_sum(1,2,3))

# variable length keyword arguements **kwargs
def print_robot_config(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_robot_config(name ="UR5",joints = 6, payload = 1.2)

# combining args and kwargs 
def log_message(level, *args,**kwargs):
    print(f"[{level}] args = {args}, kwargs = {kwargs}")

log_message("info", 1,2,4,5,6, user ="alice", action = "high")
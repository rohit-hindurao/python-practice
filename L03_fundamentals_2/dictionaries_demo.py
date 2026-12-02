robot = {
    "name": "Dexbot",
    "type": "AMR",
    "max speed": 0.26,
    "sensors": ["lidar", "IMU", "Camera"]
}

print(robot["name"])
print(robot["sensors"])

# using dict( function to create dictionaries)
d = dict(name="Alice", age=30) 

# modifying dictionary contents
robot["max speed"] = 1.0
robot["joints"] = 6 # adding new key value in the dictionary
print(robot["max speed"])

#removing elements
del robot["type"]
value = robot.pop("sensors")
robot.clear() # this one clears all itsms
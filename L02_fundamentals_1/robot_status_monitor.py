# Robot parameters
robot_name = "Waffle_01"
battery = 65
speed = 0.8
status_log = "IDLE:MOVING:CHARGING:MOVING:IDLE"

# 1. Use an f-string to print: "Robot Waffle_01 | Battery: 65%"
print(f"Robot {robot_name} | Battery: {battery}%")

# 2. Classify battery level using if/elif/else
#    >= 80: "OK", 50-79: "LOW", 20-49: "WARNING", < 20: "CRITICAL"
if battery >= 80:
    level = "OK"
elif battery >= 50:   # already < 80
    level = "LOW"
elif battery >= 20:   # already < 50
    level = "WARNING"
else:                 # below 20
    level = "CRITICAL"

# 3. Create a formatted status message:
#    "Waffle_01 | Battery: LOW | Speed: 0.80 m/s | States: 5"
states = status_log.split(":")   # ['IDLE', 'MOVING', 'CHARGING', 'MOVING', 'IDLE']
num_states = len(states)         # 5

message = f"{robot_name} | Battery: {level} | Speed: {speed:.2f} m/s | States: {num_states}"
print(message)
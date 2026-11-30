temperature = 35
humidity = 80

if temperature > 30:
    if humidity > 70:
        print("Hot and humid")
    else:
        print("Hot and dry")
elif temperature > 20:
    print("Pleasant")  # This runs
else:
    print("Cool")
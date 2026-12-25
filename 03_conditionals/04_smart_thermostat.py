device_status = "active"
temperature = 45  # Current temperature in Celsius

if device_status == "active":
    if temperature > 35:
        print("High temperature alert!")
    else:
        print("Temparature is Normal")

else:
    print("Device is offline")
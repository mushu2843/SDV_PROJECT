import random

def generate_sensor_data():
    data = {
        "speed": random.randint(0,120),
        "battery_temp": random.randint(30,90),
        "throttle": random.randint(0,100)
    }
    return data
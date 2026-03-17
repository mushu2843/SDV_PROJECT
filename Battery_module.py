def check_battery(temp):
    if temp > 70:
        return "Battery overheating"
    return "Battery normal"
def make_decision(speed_status, battery_status, safety_status):

    if battery_status == "Battery overheating":
        return "Reduce speed to safe limit"

    if safety_status == "Sensor failure detected":
        return "Activate safe mode"

    if speed_status == "Speed too high":
        return "Warning: Slow down"

    return "Vehicle operating normally"
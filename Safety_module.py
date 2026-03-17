def safety_check(data):
    if data["speed"] < 0:
        return "Sensor failure detected"
    return "System safe"
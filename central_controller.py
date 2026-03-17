from speed_module import check_speed
from battery_module import check_battery
from safety_module import safety_check
from decision_engine import make_decision


def process_vehicle_data(sensor_data):

    # Check vehicle speed
    speed_status = check_speed(sensor_data["speed"])

    # Check battery condition
    battery_status = check_battery(sensor_data["battery_temp"])

    # Run safety monitoring
    safety_status = safety_check(sensor_data)

    # Decision making
    decision = make_decision(speed_status, battery_status, safety_status)

    return speed_status, battery_status, safety_status, decision
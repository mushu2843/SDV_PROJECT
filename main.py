import time
from sensor_simulator import generate_sensor_data
from central_controller import process_vehicle_data

while True:

    sensor_data = generate_sensor_data()

    speed_status, battery_status, safety_status, decision = process_vehicle_data(sensor_data)

    print("\n----- Vehicle Status -----")
    print("Speed:", sensor_data["speed"])
    print("Battery Temp:", sensor_data["battery_temp"])

    print("Speed Module:", speed_status)
    print("Battery Module:", battery_status)
    print("Safety Module:", safety_status)

    print("Decision:", decision)

    time.sleep(2)
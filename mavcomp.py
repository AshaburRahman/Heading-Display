from pymavlink import mavutil
import serial

# Connect to Pixhawk
master = mavutil.mavlink_connection('COM11', baud=115200)

# Connect to Arduino
arduino = serial.Serial('COM22', 115200)

master.wait_heartbeat()
print("Connected to Pixhawk")

while True:
    msg = master.recv_match(type='ATTITUDE', blocking=True)

    if msg:
        yaw_deg = msg.yaw * 180.0 / 3.14159

        # Send to Arduino
        arduino.write((f"{yaw_deg:.2f}\n").encode())

        print("Yaw:", yaw_deg)
import RPi.GPIO as GPIO
import socket
import time

MOTION_PIN = 4
PC_IP = 'YOUR_PC_IP'  # Replace with your PC's IP address
PC_PORT = 9999

GPIO.setmode(GPIO.BCM)
GPIO.setup(MOTION_PIN, GPIO.IN)

def send_motion_signal():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.connect((PC_IP, PC_PORT))
        s.sendall(b'MOTION')
        print("🚨 Motion sent to PC")
    except Exception as e:
        print("❌ Connection failed:", e)
    finally:
        s.close()

try:
    print("📡 Waiting for motion...")
    while True:
        if GPIO.input(MOTION_PIN):
            send_motion_signal()
            time.sleep(15)  # Debounce: wait before sending next motion
except KeyboardInterrupt:
    GPIO.cleanup()
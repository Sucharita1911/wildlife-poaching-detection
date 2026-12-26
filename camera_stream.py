import cv2
import requests
import time

url = 'http://YOUR_PC_IP:5000/detect'  # Replace with your PC IP running Flask server

cap = cv2.VideoCapture(0)  # 0 = Default camera (USB or Pi camera)

if not cap.isOpened():
    print("❌ Cannot open camera")
    exit()

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame")
            break

        # Encode the frame as JPEG
        _, img_encoded = cv2.imencode('.jpg', frame)

        # Send POST request to Flask server
        files = {'file': ('frame.jpg', img_encoded.tobytes(), 'image/jpeg')}
        try:
            response = requests.post(url, files=files, timeout=5)
            print(f"✅ Server Response: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Error: {e}")

        time.sleep(1)  # Send one frame per second

except KeyboardInterrupt:
    print("🛑 Stopped by user.")

finally:
    cap.release()
    print("📷 Camera released.")
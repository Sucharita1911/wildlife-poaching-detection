AI-Powered Wildlife Poaching Detection System (WildEye)

A system for detecting human presence in wildlife areas, using a Raspberry Pi with a PIR motion sensor and camera, and an edge-AI model that classifies humans and animals.

Components
Raspberry Pi
PIR motion sensor
Raspberry Pi camera module 

Files
File	            What it does
motion_record.py	Records a 10-second video when the PIR sensor (GPIO 17) detects motion, and saves it as MP4
motion_signal.py	Sends a MOTION message to a PC when the PIR sensor (GPIO 4) detects motion
camera_stream.py	Sends one camera frame per second to a detection server on a PC

My Contribution
This was a team project. I worked on the hardware setup: the Raspberry Pi, PIR motion sensor and camera. The machine learning model was developed by my teammates.

How to Run
On the Raspberry Pi, install the libraries: Picamera2, RPi.GPIO, OpenCV, Requests and FFmpeg.
Replace YOUR_PC_IP in the scripts with your PC's IP address.
Run a script, for example python3 motion_record.py.

motion_signal.py and camera_stream.py need a receiving program on the PC.

Not Included

The ML model, training code, PC server and Telegram alert code are not in this repository.


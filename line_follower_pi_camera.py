import cv2
import numpy as np
import time
from collections import deque
from picamera2 import Picamera2
from libcamera import Transform
from RockyBorg import RockyBorg

# Constants
HEIGHT = 640
WIDTH = 640
ROI_HEIGHT = 150            # Increased to better detect curves
STEERING_GAIN = 0.9         # More aggressive for sharp turns
FORWARD_SPEED = 0.28        # Increased base speed
MIN_SPEED = 0.19            # Minimum speed to avoid stalling
LINE_LOST_TIMEOUT = 1.0
SMOOTHING_WINDOW = 3        # Faster reaction to curves

# RockyBorg Initialization
RB = RockyBorg()
RB.Init()
RB.SetServoPosition(0.09)  # Calibrated neutral trim
RB.MotorsOff()

# ==== PiCamera2 Initialization ====
picam2 = Picamera2()
picam2.preview_configuration.main.size = (WIDTH, HEIGHT)
picam2.preview_configuration.main.format = "RGB888"
picam2.preview_configuration.transform = Transform(hflip=0, vflip=0, rotation=90)
picam2.configure("preview")
picam2.start()
time.sleep(1)

print("? Ready. Waiting for black line...")

# ==== State Variables ====
centroid_history = deque(maxlen=SMOOTHING_WINDOW)
motors_on = False
last_seen_time = None

try:
    while True:
        # Capture and preprocess frame
        frame = picam2.capture_array()
        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)

        current_time = time.time()

        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
        _, binary = cv2.threshold(gray, 60, 255, cv2.THRESH_BINARY_INV)  # Lower threshold for better contrast
        roi = binary[HEIGHT - ROI_HEIGHT:, :]

        # Find contours
        contours, _ = cv2.findContours(roi, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        found_line = False

        if contours:
            largest = max(contours, key=cv2.contourArea)
            if cv2.contourArea(largest) > 0:
                M = cv2.moments(largest)
                if M["m00"] > 0:
                    cx = int(M["m10"] / M["m00"])
                    centroid_history.append(cx)
                    smoothed_cx = int(np.mean(centroid_history))

                    # Compute error and steering
                    error = smoothed_cx - (WIDTH // 2)
                    steering = max(-1.0, min(1.0, (error / (WIDTH // 2)) * STEERING_GAIN))
                    print(f"Centroid: {smoothed_cx}, Error: {error}, Steering: {steering:.2f}")
                    RB.SetServoPosition(steering)

                    # Adjust speed based on curve
                    abs_error = abs(error)
                    curve_factor = min(1.0, 1.0 - (abs_error / (WIDTH // 2)))
                    dynamic_speed = max(MIN_SPEED, FORWARD_SPEED * curve_factor)

                    # Drive motors
                    RB.SetMotor1(-dynamic_speed)
                    RB.SetMotor2(dynamic_speed)
                    motors_on = True
                    print("? Line detected ? motors running")

                    last_seen_time = current_time
                    found_line = True

                    # Visual Feedback (optional for debugging)
                    cy = HEIGHT - ROI_HEIGHT + 5
                    cv2.drawContours(frame[HEIGHT - ROI_HEIGHT:], [largest], -1, (0, 0, 255), 2)
                    cv2.circle(frame, (smoothed_cx, cy), 5, (0, 255, 0), -1)
                    cv2.line(frame, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), (255, 0, 0), 1)
                    x, y, w, h = cv2.boundingRect(largest)
                    cv2.rectangle(frame[HEIGHT - ROI_HEIGHT:], (x, y), (x + w, y + h), (255, 255, 0), 1)

        # Line lost logic
        if not found_line:
            if last_seen_time is None:
                last_seen_time = current_time

            time_since_seen = current_time - last_seen_time
            if time_since_seen > LINE_LOST_TIMEOUT and motors_on:
                RB.MotorsOff()
                motors_on = False
                print(f"? Line lost for {LINE_LOST_TIMEOUT}s ? motors stopped")

        # Show camera output
        cv2.imshow("Binary", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("? Exiting...")
            break

except KeyboardInterrupt:
    print("? Interrupted by user")


RB.MotorsOff()
picam2.close()
cv2.destroyAllWindows()


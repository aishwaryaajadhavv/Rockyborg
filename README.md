# Project Overview  

Rockyborg is an autonomous line-following robot designed to navigate a predefined path using real-time computer vision. 

Built with a Raspberry Pi 3, PiCamera 2, and a RockyBorg motor controller, the robot captures live video, detects a track line using OpenCV, and dynamically adjusts its steering and speed for smooth navigation.

The project demonstrates the integration of hardware and software components for real-time decision-making in embedded systems, showcasing a practical application of robotics and IoT.

# 🤖 Rockyborg – Autonomous Line-Following Robot  

### Author  
**Aishwarya Jadhav**  
Master of Science – IoT & Smart Systems  
Westsächsische Hochschule Zwickau (University of Applied Sciences Zwickau)  
📧 aishwaryajadhav2502@gmail.com  

---

## 🧩 Project Overview  
**Rockyborg** is an autonomous line-following robot designed to navigate a predefined path using real-time computer vision.  
Built with a **Raspberry Pi 3**, **PiCamera2**, and a **RockyBorg motor controller**, the robot captures live video, detects a track line using **OpenCV**, and adjusts its steering and speed dynamically for smooth navigation.

The project demonstrates the integration of **hardware and software components** for real-time decision-making in embedded systems, showcasing a practical application of robotics and IoT.

---

## ⚙️ System Architecture  

### 🧠 Components
- **Raspberry Pi 3** – Central control and processing unit  
- **PiCamera2** – Captures live video frames  
- **RockyBorg Motor Controller** – Drives DC motors and steering servo  
- **DC Motors (x2)** – Enable forward and differential motion  
- **Servo Motor** – Controls steering  
- **Battery Pack** – Portable power source  

### 🔁 Processing Pipeline
1. **Frame Capture** – PiCamera2 records real-time video.  
2. **Image Preprocessing** – Conversion to grayscale and binary thresholding to isolate the black line.  
3. **Centroid Detection** – Identifies the line’s center position using contour analysis.  
4. **Steering Control** – Calculates steering angle proportional to deviation from the center.  
5. **Speed Regulation** – Dynamically adjusts speed based on curve intensity.  
6. **Motor Execution** – Sends commands to motors and servo for movement.  

---

## 🧠 Core Features  
- Real-time **line detection** using OpenCV.  
- Adaptive **steering and speed control** for curves.  
- **Failsafe mechanism** to stop when the line is lost.  
- Modular architecture (hardware ↔ software ↔ control logic).  
- **Continuous testing pipeline** (CI/CD with GitHub Actions).  

---

## 🧪 Testing Summary  
| Test Scenario | Expected Outcome | Status |
|----------------|------------------|--------|
| Line centered | Robot moves straight | ✅ Success |
| Line offset left/right | Robot steers accordingly | ✅ Success |
| Sharp turns | Slows down and turns smoothly | ✅ Success |
| Full track loop | Completes without errors | ✅ Success |
| Battery operation | Sustained runtime | ⚠️ Improved with alternate batteries |

---

## ⚙️ Key Parameters  

| Parameter | Value | Description |
|------------|--------|-------------|
| ROI Height | 150 px | Focused bottom region for detection |
| Frame Size | 640×640 | Simplified processing |
| Steering Gain | 0.9 | Controls turn responsiveness |
| Base Speed | 0.28 | Normal forward speed |
| Minimum Speed | 0.19 | Prevents stalling |
| Timeout | 1.0 s | Stops motors if line is lost |

---

## 💡 Challenges and Solutions  

| Problem | Cause | Solution |
|----------|--------|----------|
| Lighting Sensitivity | Threshold missed faint lines | ROI and threshold tuning |
| Jerky Turns | Unstable centroid readings | Added smoothing filter (deque) |
| Motor Stall on Curves | Speed too low | Introduced minimum speed logic |
| Line Loss | Detection dropout | Timeout and auto-stop mechanism |

---

## 👩‍💻 Development Approach  
The Rockyborg was developed following **Agile & Scrum principles**:
- Weekly sprints with iterative testing.  
- Roles divided into hardware, software, and integration.  
- Continuous collaboration across tasks.  
- Regular retrospectives for improvement.  

---

## 🧰 Tools and Technologies  
- **Programming:** Python 3  
- **Libraries:** OpenCV, NumPy, Deque  
- **Hardware:** Raspberry Pi 3, PiCamera2, RockyBorg Controller  
- **Version Control:** Git & GitHub  
- **CI/CD:** GitHub Actions  

---

## 🧾 References  
- [PiBorg – RockyBorg Motor Controller](https://www.piborg.org/robots-1/rockyborg)  
- [OpenCV – Computer Vision Library](https://opencv.org)  
- [Toporov (2018) – Line Following Robot with OpenCV](https://medium.com)  

---

## 🎯 Summary  
Rockyborg successfully demonstrated an **autonomous, camera-based navigation system** integrating control systems, image processing, and real-time actuation.  
This project strengthened practical understanding of **IoT, embedded systems, and teamwork in agile development.**

---

> 🧡 *Designed and documented by **Aishwarya Jadhav***  
> For the IoT & Smart Systems Master’s Program, WHZ, Zwickau.

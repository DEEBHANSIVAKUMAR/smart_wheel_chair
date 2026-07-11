# Smart Wheelchair with Camera Assistance

## Overview

The **Smart Wheelchair with Camera Assistance** is an IoT-based assistive mobility system designed to help elderly and physically challenged individuals navigate safely. The system combines an **ESP32** for wheelchair control and a **Raspberry Pi** for real-time camera processing and object detection.

The Raspberry Pi captures live video, detects obstacles using AI, and provides voice alerts, while the ESP32 controls the wheelchair motors based on user commands.

---

## Features

* 🚀 ESP32-based wheelchair motor control
* 📷 Live camera streaming using Raspberry Pi
* 🤖 AI-powered object detection
* 🔊 Voice alerts for nearby obstacles
* ⚠️ Real-time obstacle detection
* 🔋 Battery-powered portable system
* 📡 Communication between Raspberry Pi and ESP32
* 🛡️ Improved safety during navigation

---

## Hardware Components

* Raspberry Pi 4 / Raspberry Pi 5
* ESP32 Development Board
* USB Camera / Pi Camera
* BTS7960 or L298N Motor Driver
* Two DC Motors
* Wheelchair Chassis
* 24V Battery
* Speaker
* Power Supply Module

---

## Software Stack

### Raspberry Pi

* Python
* OpenCV
* YOLOv8
* PyTorch
* NumPy
* pyttsx3 (Voice Alerts)
* Serial Communication (PySerial)

### ESP32

* Arduino IDE
* ESP32 Board Package
* Motor Driver Library
* Serial Communication

---

## System Architecture

```text
                    Camera
                       │
                       ▼
               Raspberry Pi
          (Object Detection & AI)
                       │
               Serial Communication
                       │
                       ▼
                    ESP32
                       │
                Motor Driver
                       │
              Left & Right Motors
                       │
                  Smart Wheelchair
```

---

## How It Works

1. The camera continuously captures the surroundings.
2. The Raspberry Pi processes each frame using an AI object detection model.
3. Detected obstacles are identified in real time.
4. Voice feedback alerts the user about nearby objects.
5. The Raspberry Pi sends movement or safety commands to the ESP32.
6. The ESP32 controls the motor driver to move, stop, or turn the wheelchair.

---

## Applications

* Smart Wheelchairs
* Elderly Assistance
* Hospital Mobility
* Rehabilitation Centers
* Indoor Navigation
* Obstacle Avoidance Systems

---

## Future Improvements

* EMG-based wheelchair control
* Voice command navigation
* GPS tracking
* Emergency SOS system
* Mobile application integration
* Remote monitoring
* Face recognition
* Automatic path planning

---

## Authors

**Deebhan Sivakumar**

B.Tech Information Technology

---

## License

This project is developed for educational, research, and assistive technology purposes.

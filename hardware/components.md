# EYRIS – Hardware Components

## Project Overview

EYRIS (AI-Powered Vision Guardian for the Blind) is a smart-glasses assistance system designed to help visually impaired individuals identify movement around them, read text, and send emergency alerts with location information.

The hardware system uses a Raspberry Pi as its main processing unit, a camera for visual input, audio output for voice feedback, and a shock sensor for emergency detection.

## Hardware Components

| No. | Component | Purpose |
|---|---|---|
| 1 | Raspberry Pi 3 Model B+ | Main processing unit that runs the Python backend and handles camera input, GPIO buttons, audio feedback, and emergency alerts. |
| 2 | USB Camera (Logitech) | Captures images and video frames for motion detection and visual assistance. |
| 3 | Lightweight Headphones / Handsfree | Provides audio instructions and feedback to the user. |
| 4 | Power Bank | Supplies portable power to the Raspberry Pi and connected components. |
| 5 | Shock Sensor | Detects sudden physical impact and can be used to trigger an emergency alert. |
| 6 | Push Buttons | Allow the user to activate object/motion mode, exit the mode, and trigger an emergency alert. |
| 7 | Jumper Wires | Connect the buttons and sensor to the Raspberry Pi GPIO pins. |
| 8 | MicroSD Card | Stores Raspberry Pi OS, project files, and required software. |

## GPIO Pin Configuration

The project uses the Raspberry Pi GPIO pins in BCM numbering mode.

| Function | GPIO Pin (BCM) |
|---|---|
| Object / Motion Mode Button | GPIO 17 |
| Exit Button | GPIO 27 |
| Emergency Button | GPIO 22 |

**Note:** GPIO pin assignments should match the configuration in the Python backend source code.

## Software and Connectivity

The hardware system works with the following software and services:

- Raspberry Pi OS
- Python
- Flask web server
- OpenCV for image processing and motion detection
- RPi.GPIO for button and sensor input
- Twilio API for WhatsApp emergency notifications
- Google Geolocation API for approximate location information
- `mpg123` for playing pre-recorded audio files
- Wi-Fi connection for communication with the mobile application and online services

## System Working

1. The USB camera captures video frames.
2. The Raspberry Pi processes the frames using OpenCV.
3. When motion is detected, the system plays the corresponding audio feedback.
4. The user can press the emergency button to initiate an emergency notification.
5. The backend obtains location information using the Google Geolocation API.
6. The emergency message is sent through Twilio WhatsApp integration.
7. The user can receive audio feedback through connected headphones.

## Important Implementation Note

The current Python implementation uses frame-difference-based motion detection. It does not currently implement a trained AI object-detection model such as YOLO or TensorFlow Lite.

The shock sensor is part of the proposed hardware design; confirm that it is physically connected and implemented in the current source code before describing it as a fully functional feature.

## Safety and Limitations

- The system is an assistive prototype and should not be used as a replacement for a white cane, guide dog, or other established mobility aids.
- Location obtained through IP-based geolocation may be approximate.
- Camera performance depends on lighting conditions and processing speed.
- Emergency notifications require an active internet connection and properly configured API credentials.

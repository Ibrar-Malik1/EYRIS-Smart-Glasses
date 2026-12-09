# EYRIS – AI-Powered Vision Guardian for the Blind

## Project Overview

EYRIS is a smart-glasses-based assistive system designed to support visually impaired individuals through camera-based motion detection, audio feedback, text-reading functionality, and emergency notifications.

The system uses a Logitech USB camera mounted on eyeglasses, while the Raspberry Pi 3 Model B+ and other electronic components are housed in a separate wearable box.

## Key Features

- Camera-based motion detection using OpenCV.
- Audio feedback through wired in-ear earphones.
- Text-reading mode.
- Emergency WhatsApp notifications using Twilio.
- Approximate location retrieval using Google Geolocation API.
- Flutter-based mobile application.

## Hardware Components

- Raspberry Pi 3 Model B+
- Logitech USB Camera
- Wired In-Ear Earphones (3.5mm audio jack)
- Power Bank
- Three Push Buttons
- MicroSD Card

## Technologies Used

**Backend:** Python, Flask, OpenCV, NumPy

**Mobile Application:** Flutter, Dart

**Cloud Services:** Firebase, Twilio API, Google Geolocation API

**Hardware:** Raspberry Pi 3 Model B+

## Repository Structure

```text
EYRIS-Smart-Glasses/
├── backend/
├── mobile_app/
├── docs/
├── hardware/
├── .gitignore
└── README.md
```

## Hardware Setup

The Logitech USB camera is mounted on the glasses frame. The Raspberry Pi 3B+, buttons, and other electronic components are assembled inside a separate wearable box hanging around the user's neck. Wired in-ear earphones provide audio feedback.

## Documentation

- Hardware components: `hardware/components.md`
- Circuit diagram: `hardware/circuit_diagram.png`
- Architecture diagram: `docs/architecture_diagram.png`
- Project report: `docs/project_report.pdf`

## Installation

Refer to the README files inside the `backend/` and `mobile_app/` directories for their respective setup and installation instructions.

## Project Purpose

The purpose of EYRIS is to develop an affordable assistive technology prototype that can help visually impaired individuals interact with their surroundings through audio-based feedback and emergency communication.

## Security Notice

API credentials and authentication tokens must be stored in environment variables. Never commit actual `.env` files or private credentials to GitHub.

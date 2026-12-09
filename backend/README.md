
# EYRIS – Python Backend

Python Flask backend for EYRIS, an AI-powered assistive smart glasses project for visually impaired users.

## Features

- Camera-based motion detection using OpenCV
- Audio feedback using MP3 files
- Emergency WhatsApp alerts using Twilio
- Raspberry Pi GPIO button controls
- Location retrieval using Google Geolocation API
- REST API endpoints using Flask

## Technologies

- Python
- Flask
- OpenCV
- NumPy
- Raspberry Pi GPIO
- Twilio API
- Google Geolocation API

## Project Structure

```text
backend/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── audio/
```

## Installation

1. Clone the repository.
2. Navigate to the backend directory.
3. Install the required dependencies.
4. Configure environment variables.
5. Add the required audio files to the audio folder.
6. Run the application on Raspberry Pi.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /detect | Start motion detection |
| POST | /emergency | Trigger emergency alert |
| POST | /text | Play text-reading audio |
| GET | /location | Retrieve approximate location |

## Run

```bash
python main.py
```

Server runs on port 2400.

## Hardware Requirements

- Raspberry Pi
- USB Camera
- GPIO Buttons
- Audio output device

## Note

This repository contains the Python backend component of EYRIS.

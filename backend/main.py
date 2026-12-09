from flask import Flask, jsonify
from flask_cors import CORS

import os
import cv2
import time
import numpy as np
import RPi.GPIO as GPIO
import subprocess
import requests
import threading
import atexit

from pathlib import Path
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

# =====================================
# APPLICATION CONFIGURATION
# =====================================

app = Flask(__name__)
CORS(app)

BASE_DIR = Path(__file__).resolve().parent
AUDIO_DIR = BASE_DIR / "audio"

TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH = os.getenv("TWILIO_AUTH")
EMERGENCY_WHATSAPP = os.getenv("EMERGENCY_WHATSAPP")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

client = (
    Client(TWILIO_SID, TWILIO_AUTH)
    if TWILIO_SID and TWILIO_AUTH
    else None
)

# =====================================
# GPIO CONFIGURATION
# =====================================

OBJECT_BUTTON_PIN = 17
EXIT_BUTTON_PIN = 27
EMERGENCY_BUTTON_PIN = 22

GPIO.setmode(GPIO.BCM)

GPIO.setup(OBJECT_BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(EXIT_BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(EMERGENCY_BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

atexit.register(GPIO.cleanup)

# =====================================
# AUDIO CONFIGURATION
# =====================================

audio_process = None
audio_lock = threading.Lock()


def play_audio(file_name):
    global audio_process

    audio_path = AUDIO_DIR / file_name

    if not audio_path.exists():
        print(f"Audio not found: {audio_path}")
        return

    with audio_lock:
        stop_audio()

        audio_process = subprocess.Popen(
            ["mpg123", str(audio_path)]
        )


def stop_audio():
    global audio_process

    if audio_process and audio_process.poll() is None:
        audio_process.terminate()

        try:
            audio_process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            audio_process.kill()
            audio_process.wait()

    audio_process = None


# =====================================
# EMERGENCY ALERT
# =====================================

def send_emergency_alert():

    try:
        if not client or not EMERGENCY_WHATSAPP:
            print("Twilio credentials or WhatsApp number missing.")
            return

        print("Sending emergency alert...")

        message = client.messages.create(
            from_="whatsapp:+14155238886",
            to=EMERGENCY_WHATSAPP,
            body="🚨 Emergency Alert: A blind person needs help!"
        )

        print("Alert sent:", message.sid)

        play_audio("emergency_sent.mp3")

    except Exception as error:
        print("Error sending emergency alert:", error)


# =====================================
# CAMERA / MOTION DETECTION MODE
# =====================================

def object_detection_mode():

    print("Object detection started")

    play_audio("object_mode.mp3")

    cap = cv2.VideoCapture(0)

    previous_frame = None
    cooldown = 0

    if not cap.isOpened():
        print("Camera not available")
        return

    try:
        while True:

            if GPIO.input(EXIT_BUTTON_PIN) == GPIO.LOW:
                print("Exit button pressed.")
                break

            ret, frame = cap.read()

            if not ret:
                continue

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            gray = cv2.GaussianBlur(
                gray,
                (21, 21),
                0
            )

            if previous_frame is None:
                previous_frame = gray
                continue

            delta = cv2.absdiff(previous_frame, gray)

            threshold = cv2.threshold(
                delta,
                25,
                255,
                cv2.THRESH_BINARY
            )[1]

            motion_level = np.sum(threshold)

            if motion_level > 1000000 and cooldown == 0:

                print("Movement detected!")

                play_audio("object_captured.mp3")

                cooldown = 20

            if cooldown > 0:
                cooldown -= 1

            previous_frame = gray

            time.sleep(0.2)

    finally:
        cap.release()
        stop_audio()

        print("Detection mode ended.")


# =====================================
# GPIO BUTTON MONITORING
# =====================================

def button_monitor_loop():

    print("Starting button monitor loop...")

    debounce_time = 0.2

    while True:

        # Emergency button
        if GPIO.input(EMERGENCY_BUTTON_PIN) == GPIO.LOW:

            print("Emergency button pressed!")

            send_emergency_alert()

            time.sleep(5)

        # Exit button
        if GPIO.input(EXIT_BUTTON_PIN) == GPIO.LOW:

            print("Exit button pressed!")

            stop_audio()
            play_audio("exiting_mode.mp3")

            time.sleep(5)

        time.sleep(debounce_time)


# =====================================
# FLASK API ENDPOINTS
# =====================================

@app.route("/detect", methods=["POST"])
def detect_route():

    threading.Thread(
        target=object_detection_mode,
        daemon=True
    ).start()

    return jsonify({
        "status": "Object detection started"
    })


@app.route("/emergency", methods=["POST"])
def emergency_route():

    threading.Thread(
        target=send_emergency_alert,
        daemon=True
    ).start()

    return jsonify({
        "status": "Emergency alert triggered"
    })


@app.route("/text", methods=["POST"])
def text_route():

    audio_path = AUDIO_DIR / "text_reading.mp3"

    if audio_path.exists():

        play_audio("text_reading.mp3")

        return jsonify({
            "status": "Text reading audio started"
        })

    return jsonify({
        "error": "Text reading audio file not found"
    }), 500


@app.route("/location", methods=["GET"])
def location_route():

    try:
        if not GOOGLE_API_KEY:
            raise ValueError("Google API key is missing.")

        payload = {
            "considerIp": True
        }

        response = requests.post(
            "https://www.googleapis.com/geolocation/v1/geolocate",
            params={"key": GOOGLE_API_KEY},
            json=payload,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if "location" in data:

            latitude = data["location"]["lat"]
            longitude = data["location"]["lng"]

            return jsonify({
                "latitude": latitude,
                "longitude": longitude
            })

        raise ValueError("Location data not found.")

    except Exception as error:

        print("Location error:", error)

        return jsonify({
            "latitude": 24.8607,
            "longitude": 67.0011
        })


# =====================================
# MAIN ENTRY POINT
# =====================================

if __name__ == "__main__":

    threading.Thread(
        target=button_monitor_loop,
        daemon=True
    ).start()

    print("EYRIS Flask server running on port 2400...")

    app.run(
        host="0.0.0.0",
        port=2400,
        threaded=True
    )

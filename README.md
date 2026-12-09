# EYRIS – AI-Powered Vision Guardian for the Blind

\<p align="center">   \<strong>An Assistive Smart Glasses Prototype for Visually Impaired Individuals\</strong> \</p>

\<p align="center">   A Raspberry Pi and Flutter-based assistive technology project featuring motion detection, audio feedback, and emergency communication. \</p>

---

## 📌 Project Overview

EYRIS is an assistive smart-glasses prototype designed to help visually impaired individuals interact with their surroundings through camera-based motion detection, audio feedback, and emergency communication.

The system uses a Logitech USB camera mounted on eyeglasses. A Raspberry Pi 3 Model B+ and other electronic components are housed in a separate wearable box that hangs around the user's neck.

The Raspberry Pi processes camera input and provides audio feedback through wired in-ear earphones. A Flutter-based mobile application provides the mobile interface, while the backend supports emergency notifications and approximate location retrieval.

## ✨ Key Features

- **Motion Detection:** Detects movement in the camera feed using OpenCV and image-frame comparison.
- **Audio Feedback:** Provides prerecorded audio instructions and notifications through wired earphones.
- **Text Reading Mode:** Includes a text-mode entry point in the backend.
- **Emergency Alerts:** Sends emergency WhatsApp notifications using the Twilio API.
- **Location Retrieval:** Retrieves approximate location using the Google Geolocation API.
- **Mobile Application:** Flutter-based application for interacting with the EYRIS system.

## 🏗️ System Architecture

The EYRIS system consists of three main components:

1. **Smart Glasses:** A Logitech USB camera mounted on the eyeglasses captures the surrounding environment.
2. **Wearable Raspberry Pi Unit:** A Raspberry Pi 3 Model B+ processes camera input, monitors physical buttons, and handles audio and backend operations.
3. **Mobile Application:** A Flutter application provides a mobile interface for communicating with the backend.

### Architecture Diagram

![EYRIS System Architecture](docs/architecture_diagram.jpg)

## 🔧 Hardware Components

| Component               | Purpose                                         |
| ----------------------- | ----------------------------------------------- |
| Raspberry Pi 3 Model B+ | Main processing unit                            |
| Logitech USB Camera     | Captures camera input                           |
| Wired In-Ear Earphones  | Provides audio feedback                         |
| Power Bank              | Powers the Raspberry Pi                         |
| Three Push Buttons      | Object mode, exit, and emergency controls       |
| MicroSD Card            | Raspberry Pi operating system and project files |
| Jumper Wires            | GPIO connections                                |

### Physical Setup

- The Logitech USB camera is mounted on the eyeglasses frame.
- The Raspberry Pi and electronic components are assembled inside a separate wearable box.
- The wearable box hangs around the user's neck.
- Wired in-ear earphones connect to the Raspberry Pi's 3.5 mm audio output.
- Three physical buttons are connected to Raspberry Pi GPIO pins.

### GPIO Pin Configuration

| Button      | BCM GPIO | Physical Pin |
| ----------- | -------: | -----------: |
| Object Mode |  GPIO 17 |           11 |
| Exit        |  GPIO 27 |           13 |
| Emergency   |  GPIO 22 |           15 |

The buttons use internal pull-up resistors (`GPIO.PUD_UP`) and are activated when the corresponding GPIO pin is connected to GND.

### Circuit Diagram

![EYRIS Circuit Diagram](hardware/circuit_diagram.png)

## 💻 Technologies Used

| Category                | Technologies            |
| ----------------------- | ----------------------- |
| Programming Language    | Python, Dart            |
| Backend Framework       | Flask                   |
| Computer Vision         | OpenCV, NumPy           |
| Mobile Development      | Flutter                 |
| Communication           | REST API, HTTP          |
| Emergency Notifications | Twilio WhatsApp API     |
| Location Services       | Google Geolocation API  |
| Hardware Platform       | Raspberry Pi 3 Model B+ |
| Audio Playback          | mpg123                  |

## 📂 Repository Structure

```text
EYRIS-Smart-Glasses/
│
├── backend/
│   ├── audio/
│   ├── main.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── .gitignore
│   └── README.md
│
├── mobile_app/
│   ├── android/
│   ├── assets/
│   ├── lib/
│   ├── test/
│   ├── pubspec.yaml
│   └── README.md
│
├── docs/
│   ├── architecture_diagram.jpg
│   ├── project_report.pdf
│   └── screen_shots/
│
├── hardware/
│   ├── circuit_diagram.png
│   └── components.md
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ibrar-Malik1/EYRIS-Smart-Glasses.git
cd EYRIS-Smart-Glasses
```

### 2. Backend Setup

The backend is designed to run on a Raspberry Pi with the required hardware and system dependencies.

Navigate to the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the Python dependencies:

```bash
pip install -r requirements.txt
```

Install the required audio playback utility (`mpg123`) using your Raspberry Pi operating system's package manager.

### 3. Environment Configuration

Create a `.env` file inside the `backend/` directory using `.env.example` as a reference.

Configure the following variables:

```env
TWILIO_SID=your_twilio_account_sid
TWILIO_AUTH=your_twilio_auth_token
EMERGENCY_WHATSAPP=whatsapp:+your_verified_number
GOOGLE_API_KEY=your_google_api_key
```

Ensure the Twilio WhatsApp configuration and Google Geolocation API are enabled and correctly configured.

The application must load these environment variables before starting the backend.

**Security:** Never upload your actual `.env` file, API keys, authentication tokens, or passwords to GitHub.

### 4. Start the Backend

Run the Flask application on the Raspberry Pi:

```bash
python main.py
```

The backend listens on port `2400`.

### 5. Mobile Application Setup

Navigate to the mobile application directory:

```bash
cd mobile_app
```

Install Flutter dependencies:

```bash
flutter pub get
```

Run the application on a configured Android device or emulator:

```bash
flutter run
```

For detailed component-specific instructions, refer to:

- `backend/README.md`
- `mobile_app/README.md`

## 🔌 Backend API Endpoints

The Flask backend provides the following endpoints:

| Method | Endpoint     | Description                                |
| ------ | ------------ | ------------------------------------------ |
| POST   | `/detect`    | Starts the motion detection mode           |
| POST   | `/emergency` | Triggers an emergency notification         |
| POST   | `/text`      | Plays the text-reading mode audio prompt   |
| GET    | `/location`  | Retrieves approximate location information |

**Backend Base URL:**

```text
http://<RASPBERRY_PI_IP>:2400
```

Replace `<RASPBERRY_PI_IP>` with the Raspberry Pi's actual network IP address.

## 📸 Project Screenshots

The following screenshots document the EYRIS mobile application and project implementation.

![Screenshot 1](docs/screen_shots/Picture1.jpg)
![Screenshot 2](docs/screen_shots/Picture2.jpg)
![Screenshot 3](docs/screen_shots/Picture3.jpg)
![Screenshot 4](docs/screen_shots/Picture4.jpg)
![Screenshot 5](docs/screen_shots/Picture5.jpg)
![Screenshot 6](docs/screen_shots/Picture6.jpg)
![Screenshot 7](docs/screen_shots/Picture7.jpg)
![Screenshot 8](docs/screen_shots/Picture8.jpg)
![Screenshot 9](docs/screen_shots/Picture9.jpg)
### Live Location Screen

















## 📄 Project Documentation

Additional project documentation is available in the repository:

- [Hardware Components](hardware/components.md)
- [Hardware Circuit Diagram](hardware/circuit_diagram.png)
- [System Architecture Diagram](docs/architecture_diagram.jpg)
- [Complete Project Report](docs/project_report.pdf)
- [Backend Documentation](backend/README.md)
- [Mobile Application Documentation](mobile_app/README.md)

## ⚠️ Current Implementation and Limitations

- The current computer-vision implementation uses OpenCV frame comparison to detect movement. It does not perform semantic object recognition or identify specific objects.
- The location service uses IP-based geolocation, which provides an approximate location rather than precise GPS coordinates.
- If location retrieval fails, the backend returns configured fallback coordinates.
- The current `/text` endpoint plays a prerecorded audio prompt; it does not independently perform OCR or convert camera-captured text into speech.
- Emergency WhatsApp notifications depend on valid Twilio credentials and WhatsApp configuration.
- Actual hardware operation requires a compatible Raspberry Pi environment and connected peripherals.

## 🚀 Future Improvements

Potential future enhancements include:

- AI-based object recognition using a trained computer-vision model.
- OCR-based text extraction and text-to-speech functionality.
- More accurate location tracking using dedicated GPS hardware.
- Improved mobile application integration and device monitoring.
- Enhanced accessibility and real-time audio guidance.

## 🎯 Project Purpose

EYRIS aims to explore affordable assistive technology that can improve environmental awareness and emergency communication for visually impaired individuals.

The project combines embedded systems, computer vision, mobile application development, and cloud-based services in a single assistive technology prototype.

---

**Developed as a Computer Systems Engineering Final Year Project.**

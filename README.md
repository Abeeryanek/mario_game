# Pose-Controlled Super Mario

A university project that lets you control a Super Mario game using your **body movements**, tracked in real time via your webcam using MediaPipe and OpenCV.

---

## How It Works

Your webcam feed is processed frame-by-frame using MediaPipe's pose estimation model. Key body landmarks (nose, wrists, elbows) are tracked and mapped to Mario's controls:


Lean head left: Move left 
Lean head right: Move right 
Raise either wrist above nose: Jump 

---

## Requirements

- Python **3.10.9**
- A working **webcam**
- Windows / macOS / Linux

---

## Setup

### Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

> Always use `python -m pip` on Windows to ensure packages install into the correct environment.

### Run the game

```bash
python main.py
```

---

## Dependencies

pygame~=2.5.2
PyTMX~=3.32
opencv-python~=4.10.0.82
mediapipe==0.10.14
numpy~=1.26.4

---

## Known Limitations

- Tracking accuracy drops in poor lighting — make sure your face and wrists are clearly visible
- The dead zone for left/right movement is tuned for a centered, forward-facing position
- Anonymization mode (`showAnonymization`) can be enabled in `custom_input_main.py` if required by your submission guidelines

---

## License

University assignment — not licensed for redistribution.
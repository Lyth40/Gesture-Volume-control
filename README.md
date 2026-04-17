# Gesture Volume Control

A simple Python application that uses a webcam and hand tracking to control system volume with a pinch gesture.

## Overview

This script reads webcam frames, detects a single hand using `cvzone`, and measures the distance between the thumb tip and index finger tip. The distance is mapped to the Windows master volume level using `pycaw`.

## Features

- Real-time hand tracking via webcam
- Volume control by changing thumb-index finger distance
- Displays live camera feed and FPS
- Works on Windows systems with a compatible webcam

## Requirements

- Python 3.10+ (recommended)
- Windows OS
- Webcam

## Dependencies

Install the Python dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

The project requires:

- `opencv-python`
- `numpy`
- `cvzone`
- `comtypes`
- `pycaw`

> If `opencv-python` is not already installed, it may be pulled in transitively by `cvzone`.

## Usage

Run the script from the project folder:

```bash
python "Gesture Volumw control.py"
```

Then:

1. Allow webcam access if prompted.
2. Place your hand in view of the camera.
3. Pinch or extend your thumb and index finger to lower or raise the system volume.
4. Press `q` to exit.

## Notes

- The volume control is calibrated for a hand range of approximately 20 to 140 pixels between fingertips.
- The script directly sets the master system volume on Windows.
- Ensure no other application is blocking webcam access.

## Troubleshooting

- If the camera feed does not open, verify your webcam is connected and not in use by another program.
- If `pycaw` fails, confirm you are running on Windows and have the required COM permissions.
- For low FPS, close other applications or reduce camera resolution.

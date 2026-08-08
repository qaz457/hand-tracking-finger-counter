# Hand Tracking Finger Counter

Real-time hand tracking and finger counting using [MediaPipe](https://google.github.io/mediapipe/) and OpenCV. Detects both hands via webcam, draws landmarks, and counts how many fingers are raised on each hand.

## Features

- Real-time hand detection and tracking (up to 2 hands)
- Landmark visualization with connections
- Finger counting per hand, accounting for left/right handedness
- On-screen display of hand label and finger count
- Landmark index overlay for debugging

## Demo

![demo placeholder](demo.gif)

## Requirements

- Python 3.8+
- A webcam

## Installation

```bash
git clone https://github.com/<your-username>/hand-tracking-finger-counter.git
cd hand-tracking-finger-counter
pip install -r requirements.txt
```

### requirements.txt

```
opencv-python
mediapipe
```

## Usage

```bash
python hand_tracking.py
```

- Press **q** to quit the application.

## How it works

1. Captures video frames from the webcam and flips them horizontally for a mirror-like view.
2. Converts each frame to RGB and passes it to MediaPipe's `Hands` solution.
3. For each detected hand, landmarks and connections are drawn on the frame.
4. Finger state is determined by comparing the Y-coordinate (X-coordinate for the thumb) of fingertip landmarks against their lower joints.
5. The hand label (`Left`/`Right`) and finger count are displayed on screen.

## Project structure

```
hand-tracking-finger-counter/
├── hand_tracking.py
├── requirements.txt
└── README.md
```

## Possible improvements

- More robust thumb detection using distance to the wrist instead of raw X-coordinate comparison
- Configurable detection/tracking confidence thresholds
- Toggleable debug mode for landmark index overlay
- Gesture recognition beyond simple finger counting

## License

[MIT](LICENSE)

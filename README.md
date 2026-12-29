# Face Recognition with Emotion Detection

AI course assignment by Ondoma Ambrose, 300 Level Computer Science, Covenant University

## Features

- Registers a person's face with their name
- Recognizes registered faces in real time and marks others "Unknown"
- Detects emotion: happy, sad, angry, neutral, surprise, fear, disgust

## Built with

Python, OpenCV, DeepFace (YuNet detector, SFace recognition), TensorFlow

## Setup (Windows, Python 3.13)

```
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```
python register.py             # take 5 photos of your face
python recognize.py            # show name and emotion
python emotion_detection.py    # emotion only
```

Press q to close a camera window. The first run downloads the models.

## How it works

Each face is converted into a list of numbers (an embedding). A face on camera
is matched to the closest registered one, if it is close enough.

## Limitations

- Accuracy drops in poor light or when the face is turned
- Emotion results are estimates and can be wrong
- No protection against someone holding up a photo

## Privacy

Face photos are stored only on your computer and are not uploaded to GitHub.

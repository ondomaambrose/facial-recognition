# Face Recognition with Emotion Detection

AI course assignment by Ondoma Ambrose, 300 Level Computer Science, Covenant University

## Live demo
https://facial-recognition-six.vercel.app/

Sign up with your name and face, then log in to see your name and emotion.
The first request can take about a minute while the server wakes up.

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

## Web demo
- **Frontend:** React and Tailwind, hosted on Vercel
- **Backend:** FastAPI and OpenCV (YuNet, SFace, FER+), hosted on Render

The web backend uses lighter models than the desktop scripts so it can run on a free server.

### Run it locally
Backend:
```
cd backend
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python download_models.py
python -m uvicorn main:app --reload
```
Frontend, in a second terminal:
```
cd frontend
npm install
npm run dev
```

### Demo limitations
- A photo of a registered person could fool the login
- Signups are erased when the server restarts or sleeps
- The server stores a numeric face description, not the photo

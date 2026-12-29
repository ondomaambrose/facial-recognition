from collections import deque
from pathlib import Path

import cv2
import numpy as np
from deepface import DeepFace

EMOTIONS = ["happy", "sad", "angry", "neutral", "surprise", "fear", "disgust"]
THRESHOLD = 0.593  # lower = stricter matching


def get_faces(image):
    try:
        return DeepFace.represent(image, model_name="SFace",
                                  detector_backend="yunet")
    except ValueError:  # no face found
        return []


def distance(a, b):
    a, b = np.array(a), np.array(b)
    return 1 - np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Load the registered faces
known = []
for photo in (Path(__file__).parent / "known_faces").glob("*/*.jpg"):
    faces = get_faces(cv2.imread(str(photo)))
    if faces:
        known.append((photo.parent.name, faces[0]["embedding"]))

if not known:
    raise SystemExit("No registered faces. Run register.py first.")

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise SystemExit("Could not open the webcam")

histories = {}
results = []
frame_count = 0

while True:
    ok, frame = camera.read()
    if not ok:
        break

    if frame_count % 5 == 0:
        results = []
        for face in get_faces(frame):
            area = face["facial_area"]
            x, y = max(area["x"], 0), max(area["y"], 0)
            w, h = area["w"], area["h"]
            crop = frame[y:y + h, x:x + w]
            if crop.size == 0:
                continue

            score, name = min((distance(face["embedding"], emb), person)
                              for person, emb in known)
            if score > THRESHOLD:
                name = "Unknown"

            analysis = DeepFace.analyze(crop, actions=["emotion"],
                                        detector_backend="skip")
            history = histories.setdefault(name, deque(maxlen=5))
            history.append(analysis[0]["emotion"])
            emotion = max(EMOTIONS, key=lambda e: sum(s[e] for s in history))

            results.append((x, y, w, h, f"{name} - {emotion}"))
    frame_count += 1

    for x, y, w, h, label in results:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, label, (x, max(y - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Face recognition - press q to quit", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
from collections import deque

import cv2
from deepface import DeepFace

EMOTIONS = ["happy", "sad", "angry", "neutral", "surprise", "fear", "disgust"]

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise SystemExit("Could not open the webcam")

history = deque(maxlen=5)  # recent scores, to stop the label flickering
box = None
label = ""
frame_count = 0

while True:
    ok, frame = camera.read()
    if not ok:
        break

    if frame_count % 5 == 0:
        try:
            faces = DeepFace.analyze(frame, actions=["emotion"],
                                     detector_backend="yunet")
            # Use the largest (closest) face
            face = max(faces, key=lambda f: f["region"]["w"] * f["region"]["h"])
            box = face["region"]
            history.append(face["emotion"])
            label = max(EMOTIONS, key=lambda e: sum(s[e] for s in history))
        except ValueError:  # no face found
            box = None
            history.clear()
    frame_count += 1

    if box:
        x, y, w, h = box["x"], box["y"], box["w"], box["h"]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(frame, label, (x, max(y - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    cv2.imshow("Emotion detection - press q to quit", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
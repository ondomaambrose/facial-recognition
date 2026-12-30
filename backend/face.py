from pathlib import Path

import cv2
import numpy as np

MODELS = Path(__file__).parent / "models"
EMOTIONS = ["neutral", "happy", "surprise", "sad",
            "angry", "disgust", "fear", "contempt"]

detector = cv2.FaceDetectorYN.create(str(MODELS / "yunet.onnx"), "", (320, 320), 0.8)
recognizer = cv2.FaceRecognizerSF.create(str(MODELS / "sface.onnx"), "")
emotion_net = cv2.dnn.readNetFromONNX(str(MODELS / "emotion.onnx"))


def analyze(data: bytes):
    image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("That is not a valid image")

    scale = min(1, 640 / max(image.shape[:2]))
    image = cv2.resize(image, None, fx=scale, fy=scale)

    detector.setInputSize((image.shape[1], image.shape[0]))
    _, faces = detector.detect(image)
    if faces is None or len(faces) != 1:
        raise ValueError("Make sure exactly one face is visible")

    embedding = recognizer.feature(recognizer.alignCrop(image, faces[0]))[0]
    embedding = embedding / np.linalg.norm(embedding)

    x, y, w, h = faces[0][:4].astype(int)
    crop = image[max(y, 0):y + h, max(x, 0):x + w]
    gray = cv2.resize(cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY), (64, 64))
    emotion_net.setInput(cv2.dnn.blobFromImage(gray))
    emotion = EMOTIONS[int(np.argmax(emotion_net.forward()))]

    return embedding.tolist(), emotion
from pathlib import Path

import cv2
from deepface import DeepFace

PHOTOS_NEEDED = 5

name = input("Enter your name: ").strip()
if not name or not name.replace(" ", " ").isalnum():
    raise SystemExit("Use letters, numbers and spaces only")

folder = Path(__file__).parent / "known_faces" / name
folder.mkdir(parents=True, exist_ok=True)

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise SystemExit("Could not open the webcam")

count = 0
while count < PHOTOS_NEEDED:
    ok, frame = camera.read()
    if not ok:
        break

    preview = frame.copy()
    cv2.putText(preview, f"SPACE: take photo ({count}/{PHOTOS_NEEDED})  q: quit",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.imshow("Register", preview)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord(" "):
        try:
            faces = DeepFace.extract_faces(frame, detector_backend="yunet")
        except ValueError:  
            print("No face found. Try again.")
            continue
        if len(faces) != 1:
            print("Please ensure only one face is visible. Try again.")
            continue
        count += 1
        cv2.imwrite(str(folder / f"{count}.jpg"), frame)
        print(f"Saved photo {count}")

camera.release()
cv2.destroyAllWindows()
print(f"{count} photos saved for {name}")
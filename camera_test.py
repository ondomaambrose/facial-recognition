import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open camera.")
    raise SystemExit

while True:
    ok, frame = camera.read()
    if not ok:
        print("Error: Could not read frame.")
        break

    cv2.imshow("Camera Feed - press q to quit", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
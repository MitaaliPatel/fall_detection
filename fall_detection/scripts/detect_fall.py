from ultralytics import YOLO
import cv2

# Load trained model
model = YOLO("../models/best.pt")

# Open webcam (0 = default camera)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not detected")
    exit()

print("Live fall detection started. Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO inference
    results = model(frame, conf=0.4)

    # Draw results
    annotated_frame = results[0].plot()

    cv2.imshow("Fall Detection - Live", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

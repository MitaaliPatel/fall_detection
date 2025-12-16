from ultralytics import YOLO

# Load trained model
model = YOLO("../models/best.pt")

# Run inference on video
results = model.predict(
    source="../data/local/unsafe_zone.mp4",  # change if needed
    conf=0.4,
    save=True,
    show=True
)

print("Fall detection completed!")

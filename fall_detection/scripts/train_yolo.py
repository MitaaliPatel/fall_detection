from ultralytics import YOLO

# Load YOLOv8 nano model
model = YOLO("yolov8n.pt")

# Train
model.train(
    data="/home/mpatel28/Desktop/fall detection/data/raw/data.yaml",
    epochs=50,
    imgsz=640,
    batch=16,
    name="fall_yolo",
    workers=4
)

print("Training Completed!")


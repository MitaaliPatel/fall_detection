# fall_detection
An end-to-end indoor fall detection system built using YOLOv8, trained on a Roboflow dataset and deployed on a Jetson Nano for real-time monitoring.

This project implements an indoor fall detection system using a YOLOv8 deep learning model. The goal of this project is to detect human activities such as falling, sitting, standing, sleeping, walking, and waving hands from indoor video feeds and identify fall events in real time. The system was developed as part of a course project and focuses on object detection rather than full pose estimation to keep the solution efficient and deployable on edge devices.

The model was trained using an open-source dataset obtained from Roboflow Universe:
https://universe.roboflow.com/go-ygbsj/fall-awbxa

The dataset contains labeled images for six activity classes: falling, sitting, sleeping, standing, walking, and waving hands. Due to GitHub file size limitations, the dataset has not been included in this repository. Users who wish to reproduce the results should download the dataset directly from Roboflow using the link above and place it in the appropriate directory structure.

Model training was initially attempted on an NVIDIA Jetson Nano, but training was extremely slow due to hardware limitations. To speed up training, the project was moved to Google Colab and trained using GPU acceleration. After training was completed, the best-performing model weights (best.pt) were downloaded and deployed back onto the Jetson Nano for inference and testing.

The trained model file (best.pt) has been intentionally excluded from this repository due to GitHub’s file size restrictions. To run inference, users should place the trained model inside a local models directory and update the model path inside detect_fall.py accordingly.

The scripts folder contains all Python code used for training and inference. train_yolo.py is used to train the YOLOv8 model using the Roboflow dataset, and detect_fall.py is used to run fall detection on video files or a live camera feed.

This project demonstrates an end-to-end workflow including dataset preparation, model training, performance evaluation, deployment on edge hardware, and real-time inference. With access to more diverse datasets, this system can be extended into a full elderly care monitoring solution in the future.

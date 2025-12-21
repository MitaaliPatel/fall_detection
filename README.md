# Fall Detection
An end-to-end indoor fall detection system built using YOLOv8, trained on a Roboflow dataset and deployed on a Jetson Nano for real-time monitoring.

This project focuses on building an indoor fall detection system using computer vision and deep learning. The goal is to detect fall events from indoor camera feeds without using any wearable devices. The system is designed to work in real time and be deployable on edge devices such as the NVIDIA Jetson Nano.

The project uses YOLOv8, a real-time object detection model, trained to recognize different human activities including falling, sitting, standing, sleeping, walking, and waving hands. By learning multiple activity classes, the model is able to distinguish actual fall events from normal daily movements.

The dataset used for this project was obtained from Roboflow Universe:
https://universe.roboflow.com/go-ygbsj/fall-awbxa

This dataset contains labeled images for six activity classes. The dataset itself is not included in this repository due to GitHub file size limitations. Users interested in reproducing the results can download the dataset directly from Roboflow using the link above.

The project initially started as an elderly care monitoring system with the idea of detecting unusual behavior for bedridden individuals. However, due to the lack of realistic elderly-specific datasets, the project scope was refined to focus on indoor fall detection, which allowed for a more practical and testable solution using available data.

One of the main challenges faced during this project was model training on edge hardware. Training YOLOv8 on the Jetson Nano was extremely slow due to limited GPU and memory resources. To address this, the training process was moved to Google Colab, where GPU acceleration significantly reduced training time. Once training was completed, the best-performing model weights were downloaded and deployed back onto the Jetson Nano for inference.

Another challenge involved handling large files and repository management. The dataset, trained model weights (best.pt), and video files exceeded GitHub’s file size limits. To solve this, all large files were excluded from version control, and a clean repository structure was maintained using a .gitignore file. The trained model file is intentionally not included in this repository, but the inference script can be easily updated to point to a locally stored model file.

During development, additional issues were encountered related to environment compatibility, package dependencies, and authentication while pushing code to GitHub. These were resolved by carefully managing Python environments, adjusting dependency versions, and switching from password-based GitHub authentication to token-based or SSH authentication.

After deployment, the system was tested using recorded videos as well as a live camera feed on the Jetson Nano. The model successfully detects fall events in real time and displays bounding boxes and predicted activity labels on the video output. Final training results achieved approximately 82% precision, 80% recall, and an mAP@50 of around 86%, indicating strong performance for indoor fall detection tasks.

This project demonstrates a complete machine learning pipeline, including dataset preparation, model training, performance evaluation, deployment on edge hardware, and real-time inference. It also highlights real-world challenges such as hardware limitations, dataset constraints, and deployment issues, along with the solutions used to overcome them.

Future improvements could include adding an automated alert system, improving robustness under varying lighting conditions, expanding the dataset to include elderly-specific scenarios, and extending the system back into a full elderly care monitoring solution if suitable data becomes available.

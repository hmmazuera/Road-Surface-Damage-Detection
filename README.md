# 🛣️ AI Road Infrastructure Inspector

An end-to-end Computer Vision project for automatic road surface damage detection using YOLOv8, Transfer Learning, Streamlit and Docker.

---

## Project Overview

Road surface defects such as potholes and cracks can increase accident risk, vehicle damage and road maintenance costs.

This project uses a Deep Learning object detection model to automatically identify different types of road surface damage from road images.

The application allows users to upload an image, detect road defects and visualize the detected damage together with maintenance recommendations.

---

## Problem Statement

Manual road inspections are expensive, time-consuming and difficult to scale.

The objective of this project is to develop an AI-powered inspection system capable of automatically detecting road surface defects to support infrastructure maintenance.

---

## Dataset

**Road Damage Dataset**

Source:

https://www.kaggle.com/datasets/alvarobasily/road-damage

Classes:

- Pothole
- Alligator Crack
- Lateral Crack
- Longitudinal Crack

---

## Project Structure

```
AI-Road-Infrastructure-Inspector/

│

├── app/

├── data/

├── models/

├── notebooks/

│ ├── 01_data_preparation.ipynb

│ ├── 02_model_training.ipynb

│ └── 03_model_evaluation.ipynb

├── Dockerfile

├── requirements.txt

└── README.md
```

---

## Workflow

1. Data Preparation

- Dataset exploration
- Class distribution analysis
- Bounding box verification
- Train / Validation / Test split

2. Model Training

- Transfer Learning
- YOLOv8n
- Object Detection

3. Model Evaluation

- Precision
- Recall
- mAP@50
- mAP@50-95

4. Deployment

- Streamlit
- Docker
- GitHub Actions

---

## Model Performance

| Metric | Score |
|----------|---------:|
| Precision | 0.554 |
| Recall | 0.534 |
| mAP@50 | 0.545 |
| mAP@50-95 | 0.257 |

---

## Technologies

- Python
- YOLOv8
- Ultralytics
- OpenCV
- Streamlit
- Docker
- GitHub Actions

---

## Running the Application

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app/streamlit.py
```

---

## Docker

Build

```bash
docker build -t ai-road-infrastructure-inspector .
```

Run

```bash
docker run -p 8501:8501 ai-road-infrastructure-inspector
```

---

## Results

The trained model successfully detects multiple types of road surface damage using a lightweight YOLOv8n architecture.

Detected defects are displayed with bounding boxes, confidence scores and maintenance recommendations through an interactive Streamlit application.

---

![Application](assets/home.png)
![Distribution](assets/image.png)
![Detection](assets/detection.png)
![Result](assets/summary.png)

## Future Improvements

- Train using a larger dataset
- Deploy on AWS
- Improve detection performance
- Support real-time video inspection

---

## Author

Mauricio Mazuera
- LinkedIn: "https://www.linkedin.com/in/mauricio-mazuera-a0a7a933b/"
- GitHub: "https://github.com/hmmazuera/Road-Surface-Damage-Detection"


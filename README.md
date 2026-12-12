# AI-Based Intelligent CCTV Surveillance Integrity Monitoring and Security Alert System

## 1. Project Overview

The **AI-Based Intelligent CCTV Surveillance Integrity Monitoring and Security Alert System** is a software-based intelligent surveillance solution that aims to improve the reliability and effectiveness of conventional CCTV monitoring using Artificial Intelligence (AI) and Computer Vision.

The system is designed to continuously analyse CCTV video feeds, identify camera integrity issues, detect suspicious human activities and recognise emergency hand gestures, including the Signal for Help gesture.

When an abnormal event is detected, the system generates security alerts, captures relevant evidence and maintains event logs through a centralised alert management module.

## 2. Objectives

- Monitor CCTV camera feed integrity continuously.
- Detect camera abnormalities such as blur, obstruction, masking, dirt, displacement and feed failure.
- Identify suspicious human activities from surveillance videos.
- Recognise predefined hand gestures, particularly the Signal for Help gesture.
- Generate timely alerts based on detected events.
- Maintain event logs and supporting evidence.
- Provide a dashboard for monitoring alerts and surveillance events.

## 3. Proposed System Architecture

The system consists of four major modules:

### Module 1: Camera Integrity Monitoring
- Analyse incoming CCTV frames.
- Detect blur and defocus.
- Identify camera obstruction and masking.
- Detect dirt and other visual abnormalities.
- Identify camera displacement and feed failure.

### Module 2: Suspicious Activity Detection
- Detect and track individuals in surveillance videos.
- Analyse movement and proximity between individuals.
- Identify potentially suspicious activities.
- Generate events for further assessment.

### Module 3: Emergency Hand Gesture Recognition
- Detect hands using MediaPipe.
- Recognise predefined hand gestures.
- Analyse gesture sequences over time.
- Identify the Signal for Help gesture.
- Apply temporal validation to reduce false detections.

### Module 4: Alert Management
- Receive events from all detection modules.
- Classify events according to priority.
- Capture relevant video frames as evidence.
- Store event details in a database.
- Display alerts and event history through a dashboard.

## 4. Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Hand Detection | MediaPipe |
| Deep Learning | PyTorch, TorchVision |
| Machine Learning | Scikit-learn |
| Backend | Flask, Flask-SocketIO |
| Frontend | React, HTML, CSS, JavaScript |
| Database | MySQL |
| Model Training | Google Colab |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |
| Dataset and Model Storage | Google Drive |

## 5. Project Workflow

1. Acquire video frames from CCTV cameras.
2. Perform video preprocessing.
3. Analyse frames through the camera integrity, suspicious activity and gesture recognition modules.
4. Validate detected events using appropriate thresholds and temporal analysis.
5. Forward confirmed events to the centralised alert management module.
6. Generate alerts and capture supporting evidence.
7. Store event information in the database.
8. Display alerts and event history through the dashboard.

## 6. Repository Structure

```text
AI_CCTV_Surveillance/
│
├── camera/
│
├── integrity/
│   ├── models/
│   ├── preprocessing/
│   └── evaluation/
│
├── activity/
│
├── gesture/
│
├── risk_assessment/
│
├── alerts/
│
├── database/
│
├── dashboard/
│
├── trained_models/
│
├── tests/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Development Approach

The implementation follows a combination of reproducing the methodology of the main research paper and adapting relevant techniques from supporting research papers.

Google Colab will be used for deep-learning model training, while Visual Studio Code will be used for application development, testing and integration.

GitHub will be used for source code management and team collaboration. Google Drive will be used to store datasets, research materials, training notebooks and model weights.

## 8. Team

This project is being developed by a team of four B.Tech Computer Science and Engineering students at Federal Institute of Science and Technology (FISAT).

## 9. Project Status

**Current Stage:** Initial setup and implementation preparation.

The system is under development. Individual modules will be implemented, trained, evaluated and integrated as part of the project.

## 10. Future Scope

- Improve detection accuracy under different lighting and environmental conditions.
- Support multiple CCTV camera feeds.
- Improve real-time event detection and alert delivery.
- Enhance suspicious activity classification.
- Improve gesture recognition under different camera angles and distances.
- Extend dashboard functionality and event analytics.

---

**Academic Project | B.Tech Computer Science and Engineering | FISAT**
# Smart Waste Segregation using AI

## Problem

Manual waste segregation is slow, inconsistent and unsafe.

## Solution

An AI-powered conveyor belt waste segregation system that detects waste type and triggers sorting actions automatically.

## Features

* Real-time waste detection using YOLO
* Conveyor position tracking
* Action triggering (jets / flaps)

## 🧠 AI Model

* Model: YOLO (Ultralytics)
* Classes:

  * Plastic
  * Paper
  * Metal
  * Organic
  * Textile

## Tech Stack

* Python
* OpenCV
* YOLO (Ultralytics)
* PyTorch

## How to Run

```bash
pip install -r requirements.txt
python src/main.py
```

## Project Structure

```
project/
│── src/
│── models/
│── requirements.txt
│── README.md
```

## Impact

* Faster waste processing
* Reduced human exposure
* Scalable smart city solution
* Supports UN SDG — Responsible Consumption


# 🖼️ Image Classification Using Pretrained Model

![Python](https://img.shields.io/badge/Python-3.14-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red)
![Computer Vision](https://img.shields.io/badge/AI-Computer%20Vision-green)

## 📌 Project Overview

This project implements an **Image Classification System using a Pretrained Deep Learning Model**.

The objective of this project is to classify images using an already trained AI model instead of building and training a model from scratch.

For this implementation, **MobileNetV2** is used as the pretrained model with **PyTorch and TorchVision**. The model analyzes input images and predicts the object category with a confidence score.

This project was developed as part of an **Artificial Intelligence Internship Task**.

---

# 🚀 Features

✅ Uses a pretrained deep learning model  
✅ Performs image classification using transfer learning  
✅ Supports multiple image classification  
✅ Displays predicted object labels  
✅ Shows prediction confidence percentage  
✅ Beginner-friendly implementation  
✅ No model training required  

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| PyTorch | Deep Learning Framework |
| TorchVision | Computer Vision Library |
| MobileNetV2 | Pretrained CNN Model |
| Pillow (PIL) | Image Processing |
| Matplotlib | Image Visualization |

---

# 🧠 How the Model Works

## MobileNetV2

MobileNetV2 is a lightweight Convolutional Neural Network (CNN) architecture designed for efficient image recognition.

The model is pretrained on the **ImageNet dataset**, which contains millions of images from thousands of categories.

Instead of training a new model, this project uses the knowledge already learned by MobileNetV2.

The working process:
Input Image
|
↓
Image Preprocessing
|
↓
Pretrained MobileNetV2 Model
|
↓
Feature Extraction
|
↓
Prediction
|
↓
Object Label + Confidence Score

---

# 🔄 Transfer Learning Explanation

Transfer learning is a machine learning technique where a model trained on a large dataset is reused for a new task.

In this project:

- MobileNetV2 already learned important image features.
- The pretrained knowledge is applied to new images.
- The model predicts objects without additional training.

This makes development faster and requires less computational power.

---

# 📂 Project Structure
Image-Classification-AI
│
├── images
│ │
│ ├── dog.jpg
│ ├── cat.jpg
│ └── car.jpg
│
├── image_classifier.py
│
├── test_image.py
│
├── requirements.txt
│
└── README.md
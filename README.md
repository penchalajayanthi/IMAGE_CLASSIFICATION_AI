# 🖼️ Image Classification Using Pretrained Model

## 📌 Project Overview

This project implements an **Image Classification System using a Pretrained Deep Learning Model**.

The goal of this project is to classify different types of images using a pretrained Artificial Intelligence model instead of training a model from scratch.

For this project, **MobileNetV2** is used as the pretrained model with **PyTorch and TorchVision**. The model analyzes input images and predicts the object category along with its confidence score.

This project was developed as part of an **Artificial Intelligence Internship Task**.

---

## 🚀 Features

* ✅ Uses a pretrained deep learning model
* ✅ Uses MobileNetV2 for image classification
* ✅ Supports multiple images
* ✅ Automatically processes images from the `images` folder
* ✅ Displays predicted object labels
* ✅ Displays confidence scores
* ✅ Uses image preprocessing
* ✅ Beginner-friendly implementation
* ✅ No model training required
* ✅ Demonstrates Transfer Learning

---

## 🛠️ Technologies Used

* **Python** – Programming language
* **PyTorch** – Deep learning framework
* **TorchVision** – Computer vision library
* **MobileNetV2** – Pretrained CNN model
* **Pillow (PIL)** – Image processing
* **Matplotlib** – Image visualization

---

## 🧠 Pretrained Model

### MobileNetV2

**MobileNetV2** is a lightweight Convolutional Neural Network (CNN) architecture designed for efficient image recognition.

The model is pretrained on the **ImageNet dataset**, which contains millions of images belonging to thousands of categories.

Instead of training a new model from the beginning, this project uses the knowledge already learned by MobileNetV2 to classify new images.

### Why MobileNetV2?

MobileNetV2 is useful for beginner and practical AI projects because it:

* Is lightweight
* Provides fast inference
* Requires less computational power
* Is suitable for image classification
* Can be used with transfer learning

---

## 🔄 How Transfer Learning Works

Transfer learning allows us to reuse knowledge learned by a model from a large dataset.

In this project:

1. MobileNetV2 is loaded with pretrained ImageNet weights.
2. An input image is loaded.
3. The image is resized and preprocessed.
4. MobileNetV2 extracts important visual features.
5. The model predicts the most likely ImageNet category.
6. The predicted label and confidence score are displayed.

### Workflow

```text
Input Images
     │
     ▼
Image Preprocessing
     │
     ▼
Pretrained MobileNetV2
     │
     ▼
Feature Extraction
     │
     ▼
Image Classification
     │
     ▼
Predicted Label
     │
     ▼
Confidence Score
```

---

## 📂 Project Structure

```text
Image-Classification-AI
│
├── .gitignore
├── image_classifier.py
├── README.md
├── requirements.txt
├── test_image.py
│
└── images
    ├── bicycle.jpg
    ├── car.jpg
    ├── cat.jpg
    ├── dog.jpg
    ├── girl.jpg
    ├── guitar.jpg
    ├── horse.jpg
    └── laptop.jpg
```

---

## 🖼️ Sample Images

The project currently includes the following sample images:

| Image         | Category            |
| ------------- | ------------------- |
| `bicycle.jpg` | Vehicle / Bicycle   |
| `car.jpg`     | Vehicle / Car       |
| `cat.jpg`     | Animal / Cat        |
| `dog.jpg`     | Animal / Dog        |
| `girl.jpg`    | Person              |
| `guitar.jpg`  | Musical Instrument  |
| `horse.jpg`   | Animal / Horse      |
| `laptop.jpg`  | Technology / Laptop |

These images demonstrate that the model can be tested with different types of visual content.

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/penchalajayanthi/IMAGE_CLASSIFICATION_AI.git
```

### 2. Navigate to the Project Folder

```bash
cd IMAGE_CLASSIFICATION_AI
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## 📦 Requirements

The project requires the following Python libraries:

```text
torch
torchvision
pillow
matplotlib
```

You can install them using:

```bash
pip install torch torchvision pillow matplotlib
```

---

## ▶️ How to Run

Run the main classification program:

```bash
python image_classifier.py
```

The program automatically reads supported images from the `images` folder.

Supported image formats:

```text
.jpg
.jpeg
.png
```

The model processes each image and displays its prediction.

---

## 📊 Sample Output

Example output:

```text
Loading AI Model...
Model Loaded Successfully!

====================
Image: dog.jpg

Prediction Result
----------------
Object : Labrador retriever
Confidence : 71.28 %

====================
Image: cat.jpg

Prediction Result
----------------
Object : Egyptian cat
Confidence : 89.45 %

====================
Image: car.jpg

Prediction Result
----------------
Object : Sports car
Confidence : 84.20 %
```

The exact prediction and confidence score can vary depending on the input image.

---

## 🧪 Testing an Individual Image

The project also contains:

```text
test_image.py
```

This file can be used to check whether an image can be successfully opened and processed using Pillow.

Run:

```bash
python test_image.py
```

Example:

```text
Image opened successfully
(500, 500)
```

---

## 🔍 What Happens During Prediction?

When the program runs, the following steps take place:

### Step 1 – Load Model

The pretrained MobileNetV2 model is loaded using TorchVision.

### Step 2 – Load Image

The program reads images from the `images` folder.

### Step 3 – Preprocess Image

The image is resized and normalized using the preprocessing transformations provided by the pretrained model.

### Step 4 – Model Prediction

The image is passed through MobileNetV2.

### Step 5 – Calculate Probabilities

The model generates probability scores for different ImageNet classes.

### Step 6 – Display Result

The class with the highest probability is displayed along with the confidence percentage.

---

## 🎯 Learning Outcomes

Through this project, I learned:

* Fundamentals of Artificial Intelligence
* Basics of Computer Vision
* Image classification
* Deep Learning concepts
* Pretrained AI models
* Transfer Learning
* Image preprocessing
* PyTorch implementation
* TorchVision
* Model inference
* Confidence score interpretation

---

## 💡 Advantages of Using a Pretrained Model

Training a deep learning model from scratch requires:

* Large datasets
* Significant computational resources
* Long training time
* More complex implementation

Using a pretrained model allows us to:

* Save development time
* Reduce computational requirements
* Reuse previously learned features
* Build AI applications more efficiently

---

## 🎥 Project Demonstration

The project demonstration shows:

1. Project structure
2. Pretrained MobileNetV2 loading
3. Multiple sample images
4. Image classification
5. Predicted labels
6. Confidence scores
7. GitHub repository

---

## 📌 Internship Task

**Internship:** Artificial Intelligence Internship

**Task:** Image Classification Using a Pretrained Model

**Objective:**

Use a small pretrained image classification model to classify sample images, display predicted labels, and explain how the pretrained model works.

---

## 👩‍💻 Author

PenchalaJayanthi Uddanti

B.Tech Computer Science (AI)

Aspiring AI / Software Engineer

---

## 🔗 GitHub Repository

[View the Project on GitHub](https://github.com/penchalajayanthi/IMAGE_CLASSIFICATION_AI)

---

## ⭐ Conclusion

This project demonstrates how a pretrained deep learning model can be used to perform image classification without training a model from scratch.

By using **MobileNetV2, PyTorch, and TorchVision**, the project provides a simple and practical introduction to **Computer Vision, Deep Learning, and Transfer Learning**.

⭐ If you find this project useful, consider giving the repository a star!

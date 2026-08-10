# Image Classification Using Pretrained Model
# AI Internship Task

import torch
import torchvision.transforms as transforms

from torchvision.models import mobilenet_v2, MobileNet_V2_Weights

from PIL import Image
import matplotlib.pyplot as plt


# Load pretrained MobileNetV2 model

print("Loading AI Model...")

weights = MobileNet_V2_Weights.DEFAULT

model = mobilenet_v2(
    weights=weights
)

model.eval()

print("Model Loaded Successfully!")


# Get class labels

categories = weights.meta["categories"]


# Image preprocessing

transform = weights.transforms()


# Prediction function

def classify_image(image_path):

    img = Image.open(image_path)


    # Display image

    plt.imshow(img)

    plt.axis("off")

    plt.show()


    # Prepare image

    input_image = transform(img)

    input_batch = input_image.unsqueeze(0)


    # Prediction

    with torch.no_grad():

        output = model(input_batch)


    # Convert prediction

    probabilities = torch.nn.functional.softmax(
        output[0],
        dim=0
    )


    # Top prediction

    confidence, index = torch.max(
        probabilities,
        0
    )


    label = categories[index]


    print("\nPrediction Result")

    print("----------------")

    print("Object :", label)

    print(
        "Confidence :",
        round(confidence.item()*100,2),
        "%"
    )



# Test image

import os


# Test multiple images

folder_path = "images"


for file in os.listdir(folder_path):

    if file.endswith((".jpg", ".png", ".jpeg")):

        print("\n====================")
        print("Image:", file)

        image_path = os.path.join(
            folder_path,
            file
        )

        classify_image(image_path)
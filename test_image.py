from PIL import Image

img = Image.open("images/dog.jpg")

print("Image opened successfully")
print(img.size)
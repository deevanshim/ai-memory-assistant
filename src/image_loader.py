from PIL import Image
def load_image():
    image_path = "data/sample_images/sample.jpg"
    image = Image.open(image_path)

    print("Image loaded successfully!")
    print("Size:", image.size)
    print("Format:", image.format)
load_image()


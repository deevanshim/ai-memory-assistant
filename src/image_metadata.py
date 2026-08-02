from PIL import Image
import os
def process_image(image_path):
    image = Image.open(image_path)
    filename = os.path.basename(image_path)

    width, height = image.size
    image_format = image.format

    print("Filename:", filename)
    print("Width:", width)
    print("Height:", height)
    print("Format:", image_format)


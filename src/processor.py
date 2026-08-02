import os
from PIL import Image


def process_image(file_path):
    image = Image.open(file_path)

    width, height = image.size

    metadata = {
        "filename": os.path.basename(file_path),
        "type": "Image",
        "format": image.format,
        "width": width,
        "height": height
    }

    return metadata


def process_files(folder_path):
    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            data = process_image(file_path)

            print(data)


process_files("data/sample_images")
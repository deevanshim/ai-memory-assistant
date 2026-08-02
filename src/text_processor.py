import os


def process_text(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    data = {
        "filename": os.path.basename(file_path),
        "path": file_path,
        "type": "Text",
        "extension": os.path.splitext(file_path)[1],
        "size": os.path.getsize(file_path),
        "content": content
    }

    return data


result = process_text("data/sample_images/notes.txt")

print(result)
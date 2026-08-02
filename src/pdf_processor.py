import os
from pypdf import PdfReader


def process_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    data = {
        "filename": os.path.basename(file_path),
        "path": file_path,
        "type": "PDF",
        "extension": os.path.splitext(file_path)[1],
        "size": os.path.getsize(file_path),
        "content": text
    }

    return data


result = process_pdf("data/sample_images/test.pdf")

print(result)
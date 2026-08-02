from image_metadata import process_image
from text_processor import process_text
from pdf_processor import process_pdf
from database_operations import save_file


def process_file(file_path):

    if file_path.lower().endswith((".jpg", ".jpeg", ".png")):
        data = process_image(file_path)

    elif file_path.lower().endswith(".pdf"):
        data = process_pdf(file_path)

    elif file_path.lower().endswith(".txt"):
        data = process_text(file_path)

    else:
        return

    save_file(data)

    print("File saved:", data["filename"])


process_file("data/sample_images/notes.txt")
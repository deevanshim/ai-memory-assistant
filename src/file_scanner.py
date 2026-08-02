import os


def scan_files(folder_path):
    files = os.listdir(folder_path)

    for file in files:
        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            print(file, "→ Image")

        elif file.lower().endswith(".pdf"):
            print(file, "→ PDF")

        elif file.lower().endswith((".txt", ".docx")):
            print(file, "→ Document")

        elif file.lower().endswith((".py", ".java", ".cpp", ".js")):
            print(file, "→ Code")

        else:
            print(file, "→ Other")


scan_files("data/sample_images")
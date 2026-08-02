import hashlib


def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


hash_value = calculate_hash("data/sample_images/notes.txt")

print(hash_value)
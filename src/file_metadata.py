import os
from datetime import datetime


def get_file_metadata(file_path):

    file_stats = os.stat(file_path)

    metadata = {
        "size": file_stats.st_size,
        "created": datetime.fromtimestamp(file_stats.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "modified": datetime.fromtimestamp(file_stats.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    }

    return metadata


result = get_file_metadata("data/sample_images/notes.txt")

print(result)
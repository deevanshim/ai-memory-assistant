import os
def scan_images(folder_path):
    files = os.listdir(folder_path)
    flag = False
    for file in files:
        if file.endswith(".jpg"):
            flag = True
            print(file)
    if flag == False:
        print("No such file found")
scan_images("data/sample_images")


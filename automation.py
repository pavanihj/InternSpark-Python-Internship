import os
import shutil

folder_path = input("Enter folder path: ")

try:
    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            extension = file.split(".")[-1]

            destination_folder = os.path.join(folder_path, extension.upper())

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)

            shutil.move(file_path, os.path.join(destination_folder, file))

    print("Files organized successfully!")

except Exception as e:
    print("Error:", e)
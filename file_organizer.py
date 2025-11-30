import os
import shutil
import argparse
from datetime import datetime

# -----------------------------------------------------
# FILE EXTENSION MAP
# -----------------------------------------------------
EXTENSION_MAP = {
    "PY": [".py"],
    "TXT": [".txt"],
    "CSV": [".csv"],
    "JSON": [".json"],
    "PNG": [".png", ".jpg", ".jpeg"],
    "LOG": [".log"]
}


# -----------------------------------------------------
# GET FOLDER NAME FROM EXTENSION
# -----------------------------------------------------
def get_folder_name(file_name):
    _, ext = os.path.splitext(file_name.lower())
    for folder, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return folder
    return "OTHERS"


# -----------------------------------------------------
# ORGANIZE FILES
# -----------------------------------------------------
def organize_folder(path, execute=False):
    print(f"{'EXECUTING' if execute else 'DRY-RUN'}: Organizing folder: {path}")

    for file in os.listdir(path):
        full_path = os.path.join(path, file)

        if os.path.isdir(full_path):
            continue  # Skip already organized folders

        folder_name = get_folder_name(file)
        target_folder = os.path.join(path, folder_name)

        if not os.path.exists(target_folder):
            print(f"Creating folder: {target_folder}")
            if execute:
                os.makedirs(target_folder)

        destination_path = os.path.join(target_folder, file)

        # Handle duplicate filenames
        base, ext = os.path.splitext(file)
        counter = 1
        while os.path.exists(destination_path) and execute:
            destination_path = os.path.join(target_folder, f"{base}_{counter}{ext}")
            counter += 1

        print(f"Moving: {full_path} -> {destination_path}")

        if execute:
            shutil.move(full_path, destination_path)

    print("Done!")


# -----------------------------------------------------
# MAIN FUNCTION
# -----------------------------------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize files by extension.")
    parser.add_argument("--execute", action="store_true", help="Move files for real")

    args = parser.parse_args()
    current_folder = os.getcwd()

    organize_folder(current_folder, execute=args.execute)

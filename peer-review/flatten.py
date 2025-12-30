import os
import shutil
import sys

if len(sys.argv) != 2:
    print("Usage: python3 flatten.py /path/to/folder")
    sys.exit(1)

ROOT = os.path.abspath(sys.argv[1])

if not os.path.isdir(ROOT):
    print("Error: Not a valid folder")
    sys.exit(1)

def get_unique_path(path):
    """Add __2, __3 etc if file already exists"""
    if not os.path.exists(path):
        return path

    base, ext = os.path.splitext(path)
    counter = 2
    while True:
        new_path = f"{base}__{counter}{ext}"
        if not os.path.exists(new_path):
            return new_path
        counter += 1

print(f"Processing: {ROOT}")

# Move files up
for folder in os.listdir(ROOT):
    folder_path = os.path.join(ROOT, folder)

    if not os.path.isdir(folder_path):
        continue

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if not os.path.isfile(file_path):
            continue

        new_name = f"{folder}{filename}"
        new_path = os.path.join(ROOT, new_name)
        new_path = get_unique_path(new_path)

        print(f"Moving: {file_path} → {new_path}")
        shutil.move(file_path, new_path)

# Remove empty folders
for folder in os.listdir(ROOT):
    folder_path = os.path.join(ROOT, folder)
    if os.path.isdir(folder_path) and not os.listdir(folder_path):
        print(f"Deleting empty folder: {folder}")
        os.rmdir(folder_path)

print("Done.")

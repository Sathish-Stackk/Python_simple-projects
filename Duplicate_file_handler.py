
import os
import hashlib

def calculate_hash(filepath):
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()

def find_duplicates(folder):
    files = {}

    for root, _, filenames in os.walk(folder):
        for filename in filenames:
            path = os.path.join(root, filename)

            try:
                file_hash = calculate_hash(path)
                files.setdefault(file_hash, []).append(path)
            except (OSError, PermissionError):
                continue

    print("\n--- Duplicate Files ---")

    found = False

    for paths in files.values():
        if len(paths) > 1:
            found = True
            print("\nDuplicate group:")
            for path in paths:
                print(path)

    if not found:
        print("No duplicate files found.")

folder = input("Enter folder path: ")
find_duplicates(folder)

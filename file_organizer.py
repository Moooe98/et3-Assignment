import os
import shutil
import argparse
from collections import defaultdict

# File type categories
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv"],
    "Others": []  # Will hold everything else
}

def organize_files(folder_path, simulate=False):
    if not os.path.exists(folder_path):
        print(f" Error: The folder '{folder_path}' does not exist.")
        return

    # Summary tracker
    summary = defaultdict(int)

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Determine category
        category = "Others"
        for cat, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                category = cat
                break

        # Destination folder
        dest_folder = os.path.join(folder_path, category)
        if not simulate:
            os.makedirs(dest_folder, exist_ok=True)

        # Destination path
        dest_path = os.path.join(dest_folder, filename)

        if simulate:
            print(f"[SIMULATE] Move '{filename}' → '{category}/'")
        else:
            shutil.move(file_path, dest_path)
            print(f" Moved '{filename}' → '{category}/'")

        summary[category] += 1

    # Summary report
    print("\n Summary:")
    for cat, count in summary.items():
        print(f"  {cat}: {count} file(s)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("folder", help="Path to the folder to organize")
    parser.add_argument("--simulate", action="store_true", help="Simulate the organization without moving files")
    args = parser.parse_args()

    organize_files(args.folder, simulate=args.simulate)

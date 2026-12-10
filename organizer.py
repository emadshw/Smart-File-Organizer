"""Smart File Organizer - COE203 Project 1.

Organizes files into categories based on their extensions.
Supports preview mode and actual file movement.
"""

import os
import shutil
import argparse
import sys


CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Music": [".mp3", ".wav"],
    "Videos": [".mp4", ".avi", ".mov"],
    "Archives": [".zip", ".rar"],
    "Spreadsheets": [".xlsx", ".csv"]
}


def get_category(filename):
    """Return the appropriate category for a file."""
    extension = os.path.splitext(filename)[1].lower()

    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"


def organize_files(source_folder, destination_folder, dry_run):
    """Preview or move files into category folders."""

    source_folder = os.path.realpath(source_folder)
    destination_folder = os.path.realpath(destination_folder)

    if not os.path.isdir(source_folder):
        raise ValueError("Source folder does not exist.")

    if source_folder == destination_folder:
        raise ValueError("Source and destination must be different.")

    if os.path.exists(destination_folder):
        if not os.path.isdir(destination_folder):
            raise ValueError("Destination must be a folder.")

    count = 0
    skipped = 0

    print("SMART FILE ORGANIZER")
    print("-" * 40)
    print(f"Mode: {'Dry Run' if dry_run else 'Apply'}")
    print("-" * 40)

    for filename in sorted(os.listdir(source_folder)):
        source_path = os.path.join(source_folder, filename)

        # Process regular files only.
        if not os.path.isfile(source_path) or os.path.islink(source_path):
            continue

        category = get_category(filename)
        category_folder = os.path.join(destination_folder, category)
        destination_path = os.path.join(category_folder, filename)

        # Prevent overwriting existing files.
        if os.path.lexists(destination_path):
            print(f"Skipped: {filename} already exists")
            skipped += 1
            continue

        if dry_run:
            print(f"Would move: {filename} -> {category}")
        else:
            os.makedirs(category_folder, exist_ok=True)
            shutil.move(source_path, destination_path)
            print(f"Moved: {filename} -> {category}")

        count += 1

    print("-" * 40)
    print(f"Total files processed: {count}")
    print(f"Files skipped: {skipped}")

    if count == 0 and skipped == 0:
        print("No files to organize.")

    if dry_run:
        print("Preview completed. No files were moved.")
    else:
        print("Organization completed successfully!")


def main():
    """Read command-line arguments and run the organizer."""

    parser = argparse.ArgumentParser(
        description="Smart File Organizer"
    )

    parser.add_argument(
        "--source", required=True,
        help="Path to the source folder"
    )

    parser.add_argument(
        "--dest", required=True,
        help="Path to the destination folder"
    )

    mode = parser.add_mutually_exclusive_group()

    mode.add_argument(
        "--dry-run", action="store_true",
        help="Preview changes without moving files"
    )

    mode.add_argument(
        "--apply", action="store_true",
        help="Move files into category folders"
    )

    args = parser.parse_args()

    try:
        organize_files(
            args.source,
            args.dest,
            not args.apply
        )
        return 0

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
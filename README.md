# Smart File Organizer

## Course Information
- University: Istinye University
- Course: COE203 - Advanced Python
- Project: Project 1
- Student: Mohammad Emad Abdel Razzaq Shweiki

## Project Description

Smart File Organizer is a Python application that automatically
organizes files into folders based on their extensions.

## Features

- Automatic file classification.
- File organization using dictionaries.
- Reusable functions.
- Command-line arguments.
- Dry-run preview mode.
- Duplicate file protection.
- Unknown file classification.
- Processed file counter.

## Technologies

- Python 3
- os
- shutil
- argparse

No external libraries are required.

## File Categories

- Images
- Documents
- Music
- Videos
- Archives
- Spreadsheets
- Other

## How to Run

Create a folder named test_files and add sample files.

Preview the organization:

    py organizer.py --source test_files --dest organized --dry-run

Move the files:

    py organizer.py --source test_files --dest organized --apply

Display available arguments:

    py organizer.py --help

## Testing

The application was tested with eight sample files across
six categories. Both preview and file movement worked
successfully.

The sample files were empty placeholders used to test
extension-based classification.

## Conclusion

This project demonstrates how Python can automate repetitive
file management tasks using functions, dictionaries,
loops and command-line arguments.
## Validation and Error Handling

The application includes:

- Source folder validation.
- Destination folder validation.
- Duplicate file protection.
- Case-insensitive extension matching.
- Unknown extension handling.
- Clear error messages.
- Safe preview mode enabled by default.

## Test Results

| Test Case | Result |
|---|---|
| Automatic file organization | Passed |
| Dry-run mode | Passed |
| Duplicate file protection | Passed |
| Uppercase file extensions | Passed |
| Unknown file extensions | Passed |
| Missing source folder | Passed |
| Identical source and destination | Passed |
| Command-line help | Passed |

## Limitations

- Files are classified by extension, not content.
- Subfolders are not processed recursively.
- Existing destination files are skipped.
## Creating Sample Files

Run these commands in Windows PowerShell:

    New-Item -ItemType Directory -Path test_files -Force
    New-Item -ItemType File -Path test_files/photo.jpg,test_files/report.pdf,test_files/song.mp3

The test_files and organized folders are excluded
from GitHub using .gitignore.

The organized folder is created automatically
when the application runs in apply mode.

On Linux or macOS, use python3 instead of py.

## Project Structure

- organizer.py: Main Python application.
- README.md: Project documentation.
- .gitignore: Excludes generated files.
- contributions/: Individual contribution record.
The File Organizer is a Python automation tool designed to clean and structure directories by sorting files into categorized folders based on their file extensions. It helps users maintain a clutter-free workspace by automatically identifying file types and grouping them into appropriate folders such as PY, TXT, CSV, JSON, PNG, and LOG. The project supports both dry-run mode for preview and execute mode for real file movement.
Automatically scans a folder and detects all file types

Categorizes files by extension (e.g., .py → PY, .txt → TXT)

Creates folders automatically if not already present

Moves files safely into respective directories

Duplicate-file handling (adds _1, _2 suffix)

Dry-run mode to preview actions without moving files

Execute mode to perform real file organization

Simple and user-friendly CLI interface
Technologies Used:

Python 3

OS module (directory operations)

Shutil module (file moving)

Argparse (command-line arguments)

JSON/CSV/TXT handling logic (extension mapping)
Use Case:
This project is ideal for users who frequently download or generate multiple files and want a fully automated solution to keep their folders clean. It also helps beginners understand file handling, automation scripts, and command-line tool development in Python.

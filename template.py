import os
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# List of project files and tools
list_of_files = [
    "app.py",
    "requirements.txt",
    "README.md",

    # Templates
    "templates/index.html",
    "templates/result.html",

    # Static files
    "static/css/style.css",
    "static/images/logo.png",

    # Data
    "data/crop_info.json"
]

# Create each file and its directory if it doesn't exist
for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, 'w') as f:
            pass
        logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} already exists and is not empty.")

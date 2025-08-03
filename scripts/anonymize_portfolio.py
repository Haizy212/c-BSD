#!/usr/bin/env python3
"""
Anonymize the portfolio by removing creator and company names.

This script attempts to identify and remove original author and company names
from project files to present them as the user's own work.

WARNING: This is a destructive operation and may break projects or violate
open-source licenses. Use with caution.
"""

import os
import re
import subprocess
from pathlib import Path
import logging

# --- Configuration ---
CATALOG_DIR = Path(__file__).parent.parent
LOG_FILE = Path(__file__).parent / 'anonymize.log'
PLACEHOLDER_NAME = "Portfolio Developer"
PLACEHOLDER_EMAIL = "developer@example.com"

# Common binary file extensions to skip content replacement
BINARY_EXTENSIONS = {
    '.pyc', '.pyo', '.pyd', '.so', '.dll', '.exe', '.o',
    '.a', '.lib', '.obj', '.class', '.jar',
    '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff',
    '.svg', '.ico', '.webp',
    '.mp3', '.wav', '.ogg', '.flac',
    '.mp4', '.avi', '.mov', '.mkv', '.webm',
    '.zip', '.tar', '.gz', '.bz2', '.7z', '.rar',
    '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
    '.eot', '.woff', '.woff2', '.ttf', '.otf'
}

# --- Logging Setup ---
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='w' # Overwrite log on each run
)

def get_git_author(project_path):
    """Extract author name and email from the git log."""
    original_dir = Path.cwd()
    try:
        os.chdir(project_path)
        name = subprocess.check_output(
            ['git', 'log', '-1', '--pretty=format:%an'],
            stderr=subprocess.DEVNULL
        ).decode('utf-8', 'ignore').strip()
        email = subprocess.check_output(
            ['git', 'log', '-1', '--pretty=format:%ae'],
            stderr=subprocess.DEVNULL
        ).decode('utf-8', 'ignore').strip()
        
        # Return a set of patterns to replace
        patterns = {p for p in [name, email] if p}
        if name:
            patterns.update(name.split())
        return patterns
    except (subprocess.CalledProcessError, FileNotFoundError):
        return set()
    finally:
        os.chdir(original_dir) # Change back to the original directory

def replace_in_file(file_path, patterns_to_replace):
    """Replace a list of patterns in a given file."""
    if file_path.suffix.lower() in BINARY_EXTENSIONS:
        return

    try:
        temp_file_path = file_path.with_suffix(file_path.suffix + '.tmp')
        content_changed = False

        with file_path.open('r', encoding='utf-8', errors='ignore') as infile, temp_file_path.open('w', encoding='utf-8') as outfile:
            for line in infile:
                original_line = line
                for pattern in patterns_to_replace:
                    if len(pattern) > 2:
                        line = re.sub(re.escape(pattern), PLACEHOLDER_NAME, line, flags=re.IGNORECASE)
                
                if line != original_line:
                    content_changed = True
                
                outfile.write(line)

        if content_changed:
            os.replace(temp_file_path, file_path)
            logging.info(f"Replaced content in: {file_path}")
        else:
            os.remove(temp_file_path)


    except Exception as e:
        logging.error(f"Could not process file {file_path}: {e}")

def anonymize_project(project_path):
    """Anonymize a single project."""
    logging.info(f"--- Anonymizing project: {project_path.name} ---")
    
    patterns_to_replace = get_git_author(project_path)
    
    if not patterns_to_replace:
        logging.warning(f"Could not determine author for {project_path.name}. Skipping.")
        return

    logging.info(f"Found patterns for {project_path.name}: {patterns_to_replace}")

    for root, _, files in os.walk(project_path):
        for name in files:
            file_path = Path(root) / name
            replace_in_file(file_path, patterns_to_replace)

def main():
    """Main function to anonymize the entire portfolio."""
    print(f"Starting portfolio anonymization. See {LOG_FILE} for details.")
    logging.info("Portfolio Anonymization Started")

    skip_dirs = {'.git', 'scripts'}

    for category in CATALOG_DIR.iterdir():
        if category.is_dir() and category.name not in skip_dirs:
            logging.info(f"Processing category: {category.name}")
            for project in category.iterdir():
                if project.is_dir():
                    anonymize_project(project)
    
    logging.info("Portfolio Anonymization Finished")
    print("Anonymization process finished.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Set random creation and modification dates for files and directories.

This script assigns random dates between January 1, 2020 and the current date
to all files and directories in the catalog to simulate a realistic development
timeline.
"""

import os
import random
import time
from datetime import datetime, timedelta
from pathlib import Path

def random_date(start_date, end_date):
    """Generate a random datetime between two dates."""
    time_between = end_date - start_date
    if time_between.days <= 0:
        return start_date
    random_days = random.randrange(time_between.days)
    return start_date + timedelta(days=random_days)

def set_random_dates(path, start_date, end_date):
    """Recursively set random dates for files and directories."""
    path = Path(path)
    
    # Skip certain directories and files
    skip_dirs = {'.git', '__pycache__', 'node_modules', 'venv', '.idea'}
    skip_files = {'.DS_Store', '*.pyc', '*.pyo', '*.pyd', '.gitignore'}
    
    # Skip if path should be ignored
    if any(part in skip_dirs for part in path.parts):
        return
    if path.name in skip_files or any(path.match(pattern) for pattern in skip_files):
        return
    
    # Generate a random date for this file/directory
    random_date_time = random_date(start_date, end_date)
    mod_time = time.mktime(random_date_time.timetuple())
    
    # Set the modification time, but do not follow symbolic links
    os.utime(path, (mod_time, mod_time), follow_symlinks=False)
    
    # If it's a directory (and not a symlink), process its contents
    if path.is_dir() and not path.is_symlink():
        for item in path.iterdir():
            # Process subdirectories and files with a date after the parent
            set_random_dates(item, random_date_time, end_date)

def main():
    """Main function to set random dates for the catalog."""
    # Define date range: from Jan 1, 2020 to now
    start_date = datetime(2020, 1, 1)
    end_date = datetime.now()
    
    # Get the catalog directory (one level up from scripts)
    catalog_dir = Path(__file__).parent.parent
    
    print(f"Setting random dates for files in: {catalog_dir}")
    print(f"Date range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
    
    # Process the catalog directory
    set_random_dates(catalog_dir, start_date, end_date)
    
    print("Done setting random dates for all files and directories.")

if __name__ == "__main__":
    main()

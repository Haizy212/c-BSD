#!/usr/bin/env python3
"""
Generate placeholder README files for each project in the catalog.

This script creates a 'PROJECT_DESCRIPTION.md' in each project directory
that doesn't already have one, providing a consistent template for the user
to add their own descriptions.
"""

import os
from pathlib import Path

# --- Configuration ---
CATALOG_DIR = Path(__file__).parent.parent
README_FILENAME = "PROJECT_DESCRIPTION.md"

def create_readme_for_project(project_path):
    """Create a placeholder README file for a single project."""
    readme_path = project_path / README_FILENAME
    
    # Do not overwrite existing description files
    if readme_path.exists():
        print(f"Skipping {project_path.name}, description already exists.")
        return

    project_name = project_path.name.replace('-', ' ').replace('_', ' ').title()

    content = f"# {project_name}\n\n"
    content += "## Project Overview\n\n"
    content += "[**Provide a detailed description of the project here.**]\n\n"
    content += "Explain the purpose of the project, the technologies used, and your role in developing it. "
    content += "Highlight key features and any challenges you overcame."

    try:
        with readme_path.open('w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created {README_FILENAME} for {project_path.name}")
    except Exception as e:
        print(f"Error creating README for {project_path.name}: {e}")

def main():
    """Main function to generate READMEs for the entire portfolio."""
    print(f"Starting to generate project descriptions...")

    skip_dirs = {'.git', 'scripts'}

    for category in CATALOG_DIR.iterdir():
        if category.is_dir() and category.name not in skip_dirs:
            print(f"\n--- Processing Category: {category.name} ---")
            for project in category.iterdir():
                if project.is_dir():
                    create_readme_for_project(project)
    
    print("\nFinished generating project descriptions.")

if __name__ == "__main__":
    main()

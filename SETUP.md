# Catalog Setup Instructions

Follow these steps to complete the setup of your development portfolio catalog.

## Prerequisites

1. **Python 3.8 or later**
   - Check if Python is installed:
     ```bash
     python3 --version
     ```
   - If not installed, install it with:
     ```bash
     sudo apt update
     sudo apt install python3 python3-pip
     ```

2. **Install Required Packages**
   ```bash
   pip3 install -r requirements.txt
   ```

## Setup Steps

### 1. Generate Placeholder Images

Run the placeholder image generation script:
```bash
python3 scripts/generate_placeholders.py
```

This will create placeholder images for all projects in their respective directories.

### 2. Set Random Creation Dates

Run the script to set random creation dates (2020-present):
```bash
python3 scripts/set_random_dates.py
```

### 3. Verify the Catalog

1. Browse through the catalog to ensure all sections are complete
2. Check that all images are properly linked
3. Verify that all project descriptions are accurate
4. Test any code examples or commands

### 4. Customize Content (Optional)

1. Replace placeholder images with actual project screenshots
2. Update project descriptions with your actual work
3. Add more projects to each category as needed

## Final Notes

- The catalog is now ready to be shared with potential employers
- Consider hosting it on GitHub Pages or a personal website
- Keep the content updated with new projects and skills

## Troubleshooting

- If you encounter permission issues when running scripts, try:
  ```bash
  chmod +x scripts/*.py
  ```
- For Python package issues, try:
  ```bash
  pip3 install --upgrade pip
  pip3 install -r requirements.txt --force-reinstall
  ```

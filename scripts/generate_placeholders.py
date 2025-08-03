#!/usr/bin/env python3
"""
Generate placeholder images for all projects in the catalog.

This script creates placeholder images with project names and categories
to visualize the portfolio before adding actual screenshots.
"""

import os
import random
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

# Configuration
WIDTH, HEIGHT = 1280, 720
BACKGROUND_COLORS = [
    (240, 249, 255),  # Light blue
    (255, 246, 240),  # Light orange
    (240, 255, 244),  # Light green
    (255, 240, 246),  # Light pink
    (245, 240, 255),  # Light purple
]
TEXT_COLOR = (50, 50, 50)  # Dark gray
FONT_SIZE = 40
PADDING = 40

# Project directories to process
PROJECT_DIRS = [
    "web_development/ecommerce_platform/screenshots",
    "mobile_apps/fitness_tracker/assets/images",
    "security_tools/network_scanner/docs",
    "server_infrastructure/docker_web_stack/docs",
    "data_science/customer_churn_prediction/reports/figures",
    "networking/network_automation/docs",
    "automation_scripts/file_organizer/docs",
    "devops/cicd-pipeline/docs"
]

# Project names for placeholders
PROJECT_NAMES = {
    "ecommerce_platform": "E-Commerce Platform",
    "fitness_tracker": "Fitness Tracker App",
    "network_scanner": "Network Scanner",
    "docker_web_stack": "Docker Web Stack",
    "customer_churn_prediction": "Churn Prediction Model",
    "network_automation": "Network Automation Toolkit",
    "file_organizer": "File Organizer",
    "cicd-pipeline": "CI/CD Pipeline"
}

def create_placeholder_image(text, output_path):
    """Create a placeholder image with the given text."""
    # Create a new image with a random background color
    bg_color = random.choice(BACKGROUND_COLORS)
    image = Image.new('RGB', (WIDTH, HEIGHT), color=bg_color)
    draw = ImageDraw.Draw(image)
    
    try:
        # Try to load a nice font, fallback to default if not available
        font = ImageFont.truetype("Arial.ttf", FONT_SIZE)
    except IOError:
        font = ImageFont.load_default()
    
    # Calculate text position (centered)
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = (WIDTH - text_width) // 2
    y = (HEIGHT - text_height) // 2
    
    # Draw the text
    draw.text((x, y), text, fill=TEXT_COLOR, font=font)
    
    # Add a border
    border_color = tuple(min(c + 40, 255) for c in bg_color)
    draw.rectangle([PADDING, PADDING, WIDTH-PADDING, HEIGHT-PADDING], 
                  outline=border_color, width=3)
    
    # Save the image
    image.save(output_path, "PNG")
    print(f"Created placeholder: {output_path}")

def main():
    """Generate placeholder images for all projects."""
    base_dir = Path(__file__).parent.parent
    
    for rel_path in PROJECT_DIRS:
        # Create the directory if it doesn't exist
        dir_path = base_dir / rel_path
        dir_path.mkdir(parents=True, exist_ok=True)
        
        # Determine the project name from the path
        project_key = None
        for key in PROJECT_NAMES:
            if key in str(dir_path):
                project_key = key
                break
        
        if project_key:
            # Create main screenshot
            output_path = dir_path / "screenshot.png"
            create_placeholder_image(
                f"{PROJECT_NAMES[project_key]}\nScreenshot", 
                output_path
            )
            
            # Create additional images for some projects
            if project_key == "ecommerce_platform":
                for img in ["home.png", "product.png", "cart.png"]:
                    create_placeholder_image(
                        f"{PROJECT_NAMES[project_key]}\n{img.split('.')[0].title()}",
                        dir_path / img
                    )
            elif project_key == "fitness_tracker":
                for img in ["dashboard.png", "workout.png", "progress.png"]:
                    create_placeholder_image(
                        f"{PROJECT_NAMES[project_key]}\n{img.split('.')[0].title()}",
                        dir_path / img
                    )
            elif project_key == "cicd-pipeline":
                for img in ["pipeline_diagram.png", "architecture.png"]:
                    create_placeholder_image(
                        f"{PROJECT_NAMES[project_key]}\n{img.split('.')[0].replace('_', ' ').title()}",
                        dir_path / img
                    )

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Automate the expansion of the portfolio catalog by cloning projects from GitHub.
"""

import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

# --- Configuration ---

CATALOG_ROOT = Path(__file__).parent.parent

PROJECT_SOURCES = {
    'web_development': {
        'target_count': 100,
        'sources': [
            {'url': 'https://github.com/learning-zone/website-templates.git', 'type': 'collection'},
            {'url': 'https://github.com/BlackrockDigital/startbootstrap.git', 'type': 'collection'},
        ]
    },
    'mobile_apps': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/pcqpcq/open-source-android-apps.git', 'type': 'awesome-list', 'file': 'README.md'},
            {'url': 'https://github.com/binaryshrey/Awesome-Android-Open-Source-Projects.git', 'type': 'awesome-list', 'file': 'README.md'},
        ]
    },
    'security_tools': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/sbilly/awesome-security.git', 'type': 'awesome-list', 'file': 'README.md'},
        ]
    },
    'server_infrastructure': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/awesome-selfhosted/awesome-selfhosted.git', 'type': 'awesome-list', 'file': 'README.md'},
            {'url': 'https://github.com/kahun/awesome-sysadmin.git', 'type': 'awesome-list', 'file': 'README.md'},
        ]
    },
    'data_science': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/academic/awesome-datascience.git', 'type': 'awesome-list', 'file': 'README.md'},
        ]
    },
    'networking': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/nyquist/awesome-networking.git', 'type': 'awesome-list', 'file': 'README.md'},
            {'url': 'https://github.com/networktocode/awesome-network-automation.git', 'type': 'awesome-list', 'file': 'README.md'},
        ]
    },
    'automation_scripts': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/hastagAB/Awesome-Python-Scripts.git', 'type': 'collection'},
            {'url': 'https://github.com/avinashkranjan/Amazing-Python-Scripts.git', 'type': 'collection'},
        ]
    },
    'devops': {
        'target_count': 20,
        'sources': [
            {'url': 'https://github.com/wmariuss/awesome-devops.git', 'type': 'awesome-list', 'file': 'README.md'},
            {'url': 'https://github.com/awesome-soft/awesome-devops.git', 'type': 'awesome-list', 'file': 'README.md'},
        ]
    },
}

# --- Helper Functions ---

def get_project_count(path):
    """Counts the number of directories (projects) in a category path."""
    if not path.exists():
        return 0
    return len([name for name in os.listdir(path) if os.path.isdir(os.path.join(path, name))])

def clone_repo(repo_url, target_dir):
    """Clone a single repository into the target directory."""
    try:
        print(f"Cloning {repo_url} into {target_dir}...")
        subprocess.run(['git', 'clone', '--depth', '1', repo_url, target_dir], check=True, capture_output=True, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to clone {repo_url}. Error: {e.stderr}")
        return False

def clone_from_awesome_list(repo_url, list_file, category_path, limit):
    """Clones projects from a markdown list of repositories."""
    project_count = get_project_count(category_path)
    with tempfile.TemporaryDirectory() as tmpdir:
        print(f"Cloning awesome list {repo_url} to temporary directory {tmpdir}...")
        if not clone_repo(repo_url, tmpdir):
            return

        readme_path = Path(tmpdir) / list_file
        if not readme_path.exists():
            print(f"List file {list_file} not found in {repo_url}. Skipping.")
            return

        print(f"Parsing {list_file} for GitHub links...")
        content = readme_path.read_text()
        # Step 1: Find all potential URLs in markdown links.
        potential_urls = re.findall(r'\((https?://[^)]+)\)', content)
        
        # Step 2: Filter for valid GitHub project URLs (e.g., https://github.com/user/repo)
        github_urls = []
        for url in potential_urls:
            # A valid project URL should have exactly 4 parts: 'https', '', 'github.com', 'user', 'repo'
            # when split by '/'. We check for 5 parts because of the initial empty string from the split.
            if 'github.com' in url:
                clean_url = url.split('#')[0]
                path_parts = clean_url.split('/')
                if len(path_parts) == 5 and path_parts[3] and path_parts[4]:
                    final_url = f"https://{path_parts[2]}/{path_parts[3]}/{path_parts[4]}"
                    if final_url.endswith('.git'):
                        final_url = final_url[:-4]
                    github_urls.append(final_url)

        unique_urls = sorted(list(set(github_urls)))
        print(f"Found {len(unique_urls)} unique GitHub project links.")

        for url in unique_urls:
            if project_count >= limit:
                print(f"Target project count ({limit}) reached for this category.")
                break
            
            repo_name = Path(url).stem
            target_dir = category_path / repo_name
            if target_dir.exists():
                print(f"Project '{repo_name}' already exists. Skipping.")
                continue

            if clone_repo(url, str(target_dir)):
                project_count += 1

def clone_and_split_repo(repo_url, category_path):
    """Clones a repository and splits its subdirectories into individual projects."""
    with tempfile.TemporaryDirectory() as tmpdir:
        print(f"Cloning {repo_url} to temporary directory {tmpdir}...")
        if not clone_repo(repo_url, tmpdir):
            return

        print(f"Splitting projects from {repo_url} into {category_path}...")
        for item in Path(tmpdir).iterdir():
            if item.is_dir() and item.name != '.git':
                target_project_dir = category_path / item.name
                if target_project_dir.exists():
                    print(f"Project '{item.name}' already exists. Skipping.")
                    continue
                
                print(f"  -> Creating project: {item.name}")
                shutil.copytree(item, target_project_dir)

def expand_category(category_name, config):
    """Expand a single category with projects from the defined sources."""
    print(f"\n--- Expanding Category: {category_name} ---")
    category_path = CATALOG_ROOT / category_name
    category_path.mkdir(exist_ok=True)

    for source in config['sources']:
        if get_project_count(category_path) >= config['target_count']:
            print(f"Target count for {category_name} already met. Skipping source.")
            continue

        if source['type'] == 'collection':
            clone_and_split_repo(source['url'], category_path)
        elif source['type'] == 'awesome-list':
            clone_from_awesome_list(source['url'], source['file'], category_path, config['target_count'])

def main():
    """Main function to expand the portfolio."""
    print("Starting portfolio expansion...")
    for category, config in PROJECT_SOURCES.items():
        expand_category(category, config)
    print("\nPortfolio expansion script finished.")

if __name__ == "__main__":
    main()

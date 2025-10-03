#!/usr/bin/env python3
"""
NEO Framework - Quick Results Organizer
Quick script to organize test results into proper directories
"""

import os
import shutil
import glob
from pathlib import Path
from datetime import datetime


def organize_test_results():
    """Organize test results from root directory to testing_scripts/results/"""
    
    # Create results directory structure
    results_dir = Path("testing_scripts/results")
    results_dir.mkdir(parents=True, exist_ok=True)
    
    subdirs = {
        "comprehensive": results_dir / "comprehensive",
        "advanced": results_dir / "advanced", 
        "quick": results_dir / "quick",
        "load": results_dir / "load",
        "security": results_dir / "security",
        "chaos": results_dir / "chaos",
        "performance": results_dir / "performance",
        "e2e": results_dir / "e2e",
        "monitoring": results_dir / "monitoring",
        "enterprise": results_dir / "enterprise",
        "reports": results_dir / "reports",
        "logs": results_dir / "logs"
    }
    
    for subdir in subdirs.values():
        subdir.mkdir(exist_ok=True)
    
    # Find and move test result files
    patterns = [
        "*test*report*.json",
        "*test*result*.json", 
        "*test*log*.txt",
        "*test*output*.txt",
        "*test*summary*.html",
        "*test*report*.html",
        "*test*coverage*.xml",
        "*test*results*.xml"
    ]
    
    moved_files = {}
    
    for pattern in patterns:
        files = glob.glob(pattern)
        for file_path in files:
            if os.path.isfile(file_path):
                # Determine category based on filename
                filename = os.path.basename(file_path).lower()
                
                if "comprehensive" in filename:
                    category = "comprehensive"
                elif "advanced" in filename:
                    category = "advanced"
                elif "quick" in filename:
                    category = "quick"
                elif "load" in filename:
                    category = "load"
                elif "security" in filename:
                    category = "security"
                elif "chaos" in filename:
                    category = "chaos"
                elif "performance" in filename:
                    category = "performance"
                elif "e2e" in filename or "end_to_end" in filename:
                    category = "e2e"
                elif "monitoring" in filename:
                    category = "monitoring"
                elif "enterprise" in filename:
                    category = "enterprise"
                elif filename.endswith(('.html', '.xml')):
                    category = "reports"
                elif filename.endswith('.txt'):
                    category = "logs"
                else:
                    category = "reports"
                
                # Move file to appropriate subdirectory
                dest_dir = subdirs[category]
                dest_path = dest_dir / os.path.basename(file_path)
                
                # Handle duplicate names
                counter = 1
                while dest_path.exists():
                    name, ext = os.path.splitext(os.path.basename(file_path))
                    dest_path = dest_dir / f"{name}_{counter}{ext}"
                    counter += 1
                
                shutil.move(file_path, str(dest_path))
                
                if category not in moved_files:
                    moved_files[category] = 0
                moved_files[category] += 1
    
    # Print summary
    print("Test Results Organization Complete!")
    print("=" * 50)
    print(f"Organized {sum(moved_files.values())} files:")
    for category, count in moved_files.items():
        print(f"  {category}: {count} files")
    
    print(f"\nResults are now organized in: {results_dir.absolute()}")
    
    return moved_files


if __name__ == "__main__":
    organize_test_results()

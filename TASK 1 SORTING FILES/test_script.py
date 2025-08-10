#!/usr/bin/env python3
"""
Test script for demonstrating the work of the asynchronous file sorter.
"""

import os
import shutil
from pathlib import Path

def create_test_files():
    """Creates test files of various types."""
    test_dir = Path("demo_test_files")
    
    # Create test folder
    if test_dir.exists():
        shutil.rmtree(test_dir)
    test_dir.mkdir()
    
    # Create various types of files
    test_files = [
        ("document.txt", "This is a text document"),
        ("image.png", "PNG file"),
        ("data.csv", "CSV file with data"),
        ("presentation.pptx", "PowerPoint presentation"),
        ("script.py", "Python script"),
        ("config.json", '{"key": "value"}'),
        ("archive.zip", "Archive file"),
        ("README", "File without extension"),
        ("notes.md", "# Markdown file"),
        ("video.mp4", "Video file")
    ]
    
    for filename, content in test_files:
        file_path = test_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    print(f"Created {len(test_files)} test files in folder {test_dir}")
    return test_dir

def run_demo():
    """Launches a demonstration of the sorter's work."""
    print("=== Demonstration of Asynchronous File Sorter ===\n")
    
    # Create test files
    test_dir = create_test_files()
    
    # Launch sorting
    output_dir = "demo_output"
    print(f"Launching file sorting...")
    print(f"Input folder: {test_dir}")
    print(f"Output folder: {output_dir}")
    print()
    
    # Call the main script
    import subprocess
    try:
        result = subprocess.run([
            "python", "file_sorter.py", 
            str(test_dir), 
            output_dir,
            "--log-level", "INFO"
        ], capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ Sorting successfully completed!")
            print("\nResult:")
            
            # Show the structure of results
            output_path = Path(output_dir)
            if output_path.exists():
                for item in sorted(output_path.iterdir()):
                    if item.is_dir():
                        files = list(item.iterdir())
                        print(f"📁 {item.name}/ ({len(files)} files)")
                        for file in files:
                            print(f"   📄 {file.name}")
            
            print(f"\n📊 Statistics:")
            print(f"   Input files: {len(list(test_dir.iterdir()))}")
            print(f"   Created folders: {len([x for x in output_path.iterdir() if x.is_dir()])}")
            
        else:
            print("❌ Error during sorting:")
            print(result.stderr)
            
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n=== Demonstration completed ===")

if __name__ == "__main__":
    run_demo()

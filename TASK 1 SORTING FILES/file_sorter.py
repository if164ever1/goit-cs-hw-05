#!/usr/bin/env python3
"""
Asynchronous script for sorting files by extensions.
Reads files from the source folder and distributes them into subfolders in the target folder.
"""

import asyncio
import argparse
import logging
import os
import shutil
from pathlib import Path
from typing import List, Set


async def read_folder(source_path: Path, file_extensions: Set[str]) -> List[Path]:
    """
    Asynchronously reads all files in the source folder and its subfolders.
    
    Args:
        source_path: Path to the source folder
        file_extensions: Set of found file extensions
        
    Returns:
        List of file paths
    """
    files = []
    
    try:
        # Recursively traverse all files and folders
        for item in source_path.rglob('*'):
            if item.is_file():
                files.append(item)
                # Add file extension to the set
                if item.suffix:
                    file_extensions.add(item.suffix.lower())
                else:
                    file_extensions.add('no_extension')
                    
        logging.info(f"Found {len(files)} files in folder {source_path}")
        
    except Exception as e:
        logging.error(f"Error reading folder {source_path}: {e}")
        
    return files


async def copy_file(file_path: Path, output_path: Path, extension: str) -> None:
    """
    Asynchronously copies a file to the appropriate subfolder based on extension.
    
    Args:
        file_path: Path to the source file
        output_path: Path to the target folder
        extension: File extension
    """
    try:
        # Create subfolder for extension if it doesn't exist
        extension_folder = output_path / extension.lstrip('.')
        extension_folder.mkdir(parents=True, exist_ok=True)
        
        # Form the path for the file copy
        destination_file = extension_folder / file_path.name
        
        # If a file with this name already exists, add a number
        counter = 1
        original_name = destination_file.stem
        original_suffix = destination_file.suffix
        
        while destination_file.exists():
            destination_file = extension_folder / f"{original_name}_{counter}{original_suffix}"
            counter += 1
        
        # Copy the file
        shutil.copy2(file_path, destination_file)
        logging.info(f"Copied: {file_path.name} -> {destination_file}")
        
    except Exception as e:
        logging.error(f"Error copying file {file_path}: {e}")


async def main():
    """Main program function."""
    # Argument parser setup
    parser = argparse.ArgumentParser(
        description="Asynchronous script for sorting files by extensions"
    )
    parser.add_argument(
        "source_folder",
        help="Path to the source folder with files"
    )
    parser.add_argument(
        "output_folder",
        help="Path to the target folder for sorting"
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        default="INFO",
        help="Logging level (default: INFO)"
    )
    
    args = parser.parse_args()
    
    # Logging setup
    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("file_sorter.log", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
    
    # Encoding setup for Windows
    if os.name == 'nt':
        os.environ['PYTHONIOENCODING'] = 'utf-8'
    
    # Check if source folder exists
    source_path = Path(args.source_folder)
    if not source_path.exists():
        logging.error(f"Source folder does not exist: {source_path}")
        return
    
    if not source_path.is_dir():
        logging.error(f"Specified path is not a folder: {source_path}")
        return
    
    # Create target folder if it doesn't exist
    output_path = Path(args.output_folder)
    output_path.mkdir(parents=True, exist_ok=True)
    
    logging.info(f"Starting file sorting")
    logging.info(f"Source folder: {source_path}")
    logging.info(f"Target folder: {output_path}")
    
    # Set for storing found extensions
    file_extensions = set()
    
    # Read all files from the source folder
    files = await read_folder(source_path, file_extensions)
    
    if not files:
        logging.warning("No files found for sorting")
        return
    
    # Create tasks for copying each file
    copy_tasks = []
    for file_path in files:
        extension = file_path.suffix.lower() if file_path.suffix else 'no_extension'
        task = copy_file(file_path, output_path, extension)
        copy_tasks.append(task)
    
    # Run all tasks asynchronously
    await asyncio.gather(*copy_tasks, return_exceptions=True)
    
    # Output statistics
    logging.info(f"Sorting completed!")
    logging.info(f"Processed files: {len(files)}")
    logging.info(f"Found extensions: {len(file_extensions)}")
    logging.info(f"Extensions: {', '.join(sorted(file_extensions))}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Program interrupted by user")
    except Exception as e:
        logging.error(f"Critical error: {e}")

# Asynchronous File Sorter by Extensions

This Python script is designed for asynchronous sorting of files by their extensions. The script reads all files from the specified source folder and distributes them into subfolders in the destination directory based on file extensions.

## Features

- **Asynchronous processing**: Uses `asyncio` for efficient processing of large numbers of files
- **Recursive scanning**: Processes all files in the source folder and its subfolders
- **Automatic folder creation**: Creates subfolders for each extension automatically
- **Name conflict handling**: Adds a number to the filename if a file with that name already exists
- **Logging**: Detailed logging of all operations and errors
- **Flexibility**: Supports various logging levels and command line arguments

## Requirements

- Python 3.7 or newer
- Standard Python libraries (asyncio, argparse, logging, os, shutil, pathlib, typing)

## Usage

### Basic usage

```bash
python file_sorter.py "path/to/source/folder" "path/to/target/folder"
```

### Example

```bash
python file_sorter.py "C:\Users\Username\Documents" "C:\Users\Username\SortedFiles"
```

### Additional options

```bash
# With detailed logging
python file_sorter.py "source_folder" "output_folder" --log-level DEBUG

# With warnings only
python file_sorter.py "source_folder" "output_folder" --log-level WARNING
```

## Command line arguments

- `source_folder` (required): Path to the source folder with files to sort
- `output_folder` (required): Path to the target folder for file distribution
- `--log-level` (optional): Logging level (DEBUG, INFO, WARNING, ERROR). Default: INFO

## Output structure

The script creates the following folder structure in the target directory:

```
output_folder/
├── txt/          # .txt files
├── pdf/          # .pdf files
├── jpg/          # .jpg files
├── docx/         # .docx files
├── no_extension/ # Files without extension
└── ...
```

## Logging

The script creates a `file_sorter.log` file with detailed information about all operations. Logs are also output to the console.

### Log example

```
2024-01-15 10:30:15,123 - INFO - Starting file sorting
2024-01-15 10:30:15,124 - INFO - Source folder: C:\Users\Username\Documents
2024-01-15 10:30:15,125 - INFO - Target folder: C:\Users\Username\SortedFiles
2024-01-15 10:30:15,200 - INFO - Found 25 files in folder C:\Users\Username\Documents
2024-01-15 10:30:15,250 - INFO - Copied: document1.txt -> C:\Users\Username\SortedFiles\txt\document1.txt
2024-01-15 10:30:15,300 - INFO - Copied: image1.jpg -> C:\Users\Username\SortedFiles\jpg\image1.jpg
2024-01-15 10:30:15,350 - INFO - Sorting completed!
2024-01-15 10:30:15,351 - INFO - Processed files: 25
2024-01-15 10:30:15,352 - INFO - Found extensions: 8
2024-01-15 10:30:15,353 - INFO - Extensions: docx, jpg, pdf, png, txt, xlsx, zip, no_extension
```

## Error handling

The script handles the following types of errors:

- Non-existent folders
- File access errors
- Copy errors
- Folder creation errors
- Critical program errors

## Security

- The script does not delete original files
- Uses `shutil.copy2()` to preserve metadata
- Checks folder existence before starting work
- Handles filename conflicts

## Notes

- Files without extensions are placed in the "no_extension" folder
- File extensions are automatically converted to lowercase
- The script creates the target folder automatically if it doesn't exist
- All operations are performed asynchronously for maximum efficiency

## License

This project is created for educational purposes.

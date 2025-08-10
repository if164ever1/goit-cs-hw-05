# Quick Start

## Quick Launch

### 1. Check Python
```bash
python --version
# Should be Python 3.7 or newer
```

### 2. Launch sorting
```bash
# Basic usage
python file_sorter.py "path/to/source/folder" "path/to/target/folder"

# Example
python file_sorter.py "C:\Users\Username\Downloads" "C:\Users\Username\Downloads\organized"
```

### 3. Demonstration
```bash
# Launch demo for testing
python test_script.py
```

## Main commands

```bash
# Help
python file_sorter.py --help

# Detailed logging
python file_sorter.py "source" "output" --log-level DEBUG

# Warnings only
python file_sorter.py "source" "output" --log-level WARNING
```

## Project structure

```
goit-cs-hw-05/
├── file_sorter.py      # Main script
├── test_script.py      # Demo script
├── README.md           # Detailed documentation
├── examples.md         # Usage examples
├── requirements.txt    # Dependencies
└── .gitignore         # Git settings
```

## Work result

The script will create folder structure:
```
output/
├── txt/               # .txt files
├── pdf/               # .pdf files
├── jpg/               # .jpg files
├── docx/              # .docx files
└── no_extension/      # Files without extension
```

## Logging

- Logs are saved in `file_sorter.log`
- Output to console
- Logging level is configured via `--log-level`

## Supported formats

The script automatically recognizes all file extensions and creates appropriate folders.

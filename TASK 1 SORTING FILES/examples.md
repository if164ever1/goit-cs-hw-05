# Usage Examples for Asynchronous File Sorter

## Basic examples

### 1. Sorting files from current folder

```bash
# Sort files from current folder into "sorted" folder
python file_sorter.py . sorted
```

### 2. Sorting files from specific folder

```bash
# Sort files from Documents folder into "organized_files" folder
python file_sorter.py "C:\Users\Username\Documents" "C:\Users\Username\organized_files"
```

### 3. Sorting with detailed logging

```bash
# Use DEBUG logging level for detailed information
python file_sorter.py "source_folder" "output_folder" --log-level DEBUG
```

### 4. Sorting with warnings only

```bash
# Show only warnings and errors
python file_sorter.py "source_folder" "output_folder" --log-level WARNING
```

## Usage scenarios

### Scenario 1: Organizing downloads

```bash
# Sort files from downloads folder
python file_sorter.py "C:\Users\Username\Downloads" "C:\Users\Username\Downloads\organized"
```

**Result:**
```
organized/
├── pdf/          # PDF documents
├── jpg/          # Images
├── mp4/          # Video
├── zip/          # Archives
├── docx/         # Word documents
└── no_extension/ # Files without extension
```

### Scenario 2: Organizing work documents

```bash
# Sort work documents
python file_sorter.py "C:\Work\Documents" "C:\Work\Documents\sorted"
```

**Result:**
```
sorted/
├── xlsx/         # Excel spreadsheets
├── pptx/         # PowerPoint presentations
├── docx/         # Word documents
├── pdf/          # PDF files
├── txt/          # Text files
└── csv/          # CSV data
```

### Scenario 3: Organizing photos

```bash
# Sort photos by types
python file_sorter.py "C:\Photos" "C:\Photos\organized"
```

**Result:**
```
organized/
├── jpg/          # JPEG images
├── png/          # PNG images
├── raw/          # RAW files
├── mp4/          # Video
└── mov/          # QuickTime video
```

## Advanced capabilities

### Automation through scripts

Create a batch file for Windows:

```batch
@echo off
REM organize_downloads.bat
python file_sorter.py "C:\Users\%USERNAME%\Downloads" "C:\Users\%USERNAME%\Downloads\organized"
echo Sorting completed!
pause
```

### Usage in Python scripts

```python
import subprocess
import asyncio

async def organize_files():
    """Asynchronously organizes files."""
    process = await asyncio.create_subprocess_exec(
        "python", "file_sorter.py", "source", "output",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    
    stdout, stderr = await process.communicate()
    
    if process.returncode == 0:
        print("Files successfully organized!")
        print(stdout.decode())
    else:
        print("Error:", stderr.decode())

# Launch
asyncio.run(organize_files())
```

### Integration with task scheduler

Add to Windows Task Scheduler:

```bash
# Command to execute
python "C:\path\to\file_sorter.py" "C:\source" "C:\output"

# Schedule: daily at 18:00
```

## Tips and recommendations

### 1. Backup
Always make a backup of important files before sorting.

### 2. Testing
First test the script on a small number of files.

### 3. Logging
Use DEBUG level for the first run to make sure everything works correctly.

### 4. Name conflicts
The script automatically handles filename conflicts by adding a number to the name.

### 5. Large volumes
For very large volumes of files, the script uses asynchronous processing for efficiency.

## Error handling

### Common errors and their solutions

1. **Folder doesn't exist**
   ```
   Error: Source folder does not exist: /path/to/folder
   ```
   **Solution:** Check the correctness of the folder path.

2. **Missing access rights**
   ```
   Error: Permission denied
   ```
   **Solution:** Run the script with administrator rights.

3. **File is busy**
   ```
   Error: The process cannot access the file
   ```
   **Solution:** Close all programs that use the file.

## Monitoring and analytics

### Viewing logs

```bash
# View logs in real time
Get-Content file_sorter.log -Wait

# Search for errors
Select-String "ERROR" file_sorter.log

# Daily statistics
Get-Content file_sorter.log | Select-String "Processed files"
```

### Performance analysis

The script automatically logs:
- Number of processed files
- Execution time of operations
- Types of found extensions
- Errors and warnings

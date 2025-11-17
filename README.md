# File-Timestamp: Batch File Timestamping Tool

A simple, user-friendly Python script designed for batch renaming files in a specified directory by appending a timestamp to their names.

## 🚀 Quick Start

### Basic Usage

```bash
# Interactive mode (Recommended for beginners)
python file_timestamp_tool.py

# Direct execution via command line (specify parameters)
python file_timestamp_tool.py "File Extension"
```

### Usage Examples

```bash
# Process all .jpg files in the 'input/' directory
python file_timestamp_tool.py .jpg

# Process all .txt files in the 'input/' directory
python file_timestamp_tool.py .txt

# Preview mode (See the effect without actual file processing)
python file_timestamp_tool.py .png --preview
```

### Quick Demo

```bash
# Run the example script (automatically creates test files in the 'example/' folder)
python example_usage.py
```

## 📁 Folder Structure

```
File-Timestamp/
├── file_timestamp_tool.py      # Main program script
├── README.md                   # Detailed usage instructions
├── example_usage.py            # Script for demonstration
├── input/                      # Input directory (Place files to be processed here)
└── output/                     # Output directory (Processed files are saved here)
```

## 📝 Features

  * ✅ **Batch Processing**: Efficiently handles all files of a specified type in the `input` folder.
  * ✅ **Timestamp Format**: Uses the format `YYYYMMDD_HHMMSS` (e.g., `20241201_143052`).
  * ✅ **Smart Detection**: Automatically skips files that already contain a timestamp.
  * ✅ **Preview Mode**: Review the renaming effect before committing to file changes.
  * ✅ **Safety & Protection**: Robust error handling and file conflict detection.
  * ✅ **Full Unicode Support**: Complete support for Chinese (and other) paths and filenames.
  * ✅ **File Copying**: Original files are preserved; processed copies are saved to the `output` folder.

## 🔧 Renaming Example

**Before Processing (`input/` folder):**

```
photo1.jpg
photo2.jpg
document.txt
```

**After Processing (`output/` folder):**

```
photo1_20241201_143052.jpg
photo2_20241201_143052.jpg
document_20241201_143052.txt
```

## 📋 How to Use

1.  **Prepare Files**: Place the files you want to process into the `input` directory.
2.  **Run Script**: Execute the tool via `python file_timestamp_tool.py`.
3.  **Enter Extension**: Input the file extension (e.g., `.jpg`, `.txt`, `.mp4`).
4.  **Choose Preview**: Select whether to run in preview mode (recommended first).
5.  **Confirm Execution**: Confirm to proceed (if using preview mode).
6.  **Check Results**: The timestamped files will appear in the `output` directory.

### Using the Example Folder

  * The project includes an `example` folder for testing.
  * Running `python example_usage.py` will automatically create test files within the `example` folder.
  * All testing operations are confined to the `example` folder and will not affect other directories.

## ⚠️ Notes & Caveats

  * Timestamp format: `Year(4-digit)Month(2-digit)Day(2-digit)_Hour(2-digit)Minute(2-digit)Second(2-digit)`.
  * Files already containing a timestamp will be automatically skipped.
  * If the generated output filename already exists, that file will be skipped to prevent overwriting.
  * All file types are supported; ensure you specify the correct extension.
  * Original files are never modified; the processed files are duplicates.

## 🛠️ System Requirements

  * Python 3.6 or higher.
  * No external dependencies required (uses only the Python standard library).

## 📞 Troubleshooting

If you encounter issues, please check the following:

1.  Verify that the `input` folder exists and contains files.
2.  Ensure the file extension includes the dot (e.g., `.jpg` not `jpg`).
3.  Confirm you have sufficient file operation permissions.
4.  Check write permissions for the `output` folder.

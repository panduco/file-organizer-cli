# 📂 File Organizer CLI

A Python tool to automatically organize messy directories by grouping files into folders based on their file types.

Stop wasting time manually dragging and dropping files. Point this tool at a folder (like your Downloads), and it handles the rest safely.

![Python](https://img.shields.io/badge/Python-3.6%2B-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Dry Run Mode (Safety First):** By default, the tool only *simulates* the organization process so you can review changes before they happen.
- **Comprehensive Rules:** Supports 50+ file extensions across 9 categories (Images, Code, Documents, etc.).
- **Smart Handling:** Unknown file types are automatically moved to an `"Other"` folder, ensuring no file is left behind.
- **Fast & Lightweight:** Uses Python's native `pathlib` and `shutil` for instant performance.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/file-organizer-cli.git
   cd file-organizer-cli
   ```

2. **Set up Virtual Environment (Optional but recommended):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

## 💻 Usage

### 1. Preview Changes (Dry Run)
Always run this first! It shows you what *would* happen without actually moving files.

```bash
python organize.py "path/to/your/folder"
```

**Output:**
```text
Scanning: path/to/your/folder
--- DRY RUN MODE (No files will be moved) ---
[Move] vacation.jpg -> .../Images/
[Move] report.pdf -> .../Documents/
[Move] script.py -> .../Code/
[Move] unknown.xyz -> .../Other/

Summary: 4 files processed.
```

### 2. Execute Organization
If the preview looks good, add the `--execute` flag to move the files for real.

```bash
python organize.py "path/to/your/folder" --execute
```

## 📋 Supported Categories

The script automatically sorts files into these folders:

| Folder       | Extensions                                                                 |
|--------------|----------------------------------------------------------------------------|
| **Images**   | `.jpg`, `.png`, `.gif`, `.svg`, `.bmp`, `.webp`, `.tiff`, `.ico`           |
| **Documents**| `.pdf`, `.docx`, `.txt`, `.xlsx`, `.pptx`, `.rtf`, `.odt`                  |
| **Code**     | `.py`, `.js`, `.html`, `.css`, `.cpp`, `.java`, `.php`, `.go`, `.swift`    |
| **Data**     | `.csv`, `.json`, `.xml`, `.sql`, `.db`, `.yaml`, `.tsv`                    |
| **Archives** | `.zip`, `.tar`, `.gz`, `.rar`, `.7z`, `.iso`                               |
| **Audio**    | `.mp3`, `.wav`, `.aac`, `.flac`, `.ogg`, `.m4a`                            |
| **Video**    | `.mp4`, `.mkv`, `.mov`, `.avi`, `.webm`                                    |
| **Executables**| `.exe`, `.msi`, `.bin`, `.dmg`, `.apk`, `.bat`                           |
| **Fonts**    | `.ttf`, `.otf`, `.woff`                                                    |
| **Other**    | Any file extension not listed above.                                       |

## 🔧 Customization

You can easily add your own rules by editing the `RULES` dictionary inside `organize.py`.

```python
RULES = {
    "MyCustomFolder": [".custom_ext"],
    # ... existing rules
}
```

## ⚠️ Disclaimer

Always use **Dry Run mode** first to ensure the tool organizes your files exactly how you expect. The author is not responsible for files moved to unexpected locations.

## 📜 License

This project is licensed under the MIT License.
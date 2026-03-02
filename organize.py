import argparse
import shutil
from pathlib import Path

# Define the rules: Folder Name -> Extensions
RULES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".rtf", ".odt"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".c", ".java", ".php", ".sh", ".swift", ".go"],
    "Data": [".csv", ".json", ".xml", ".sql", ".db", ".yaml", ".tsv"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z", ".iso", ".bz2"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"],
    "Video": [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm"],
    "Executables": [".exe", ".msi", ".bin", ".dmg", ".apk", ".bat"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2", ".fnt"]
}

def organize_folder(folder_path, dry_run=True):
    target_path = Path(folder_path)

    # 1. Validation
    if not target_path.exists():
        print(f"Error: Path '{folder_path}' does not exist.")
        return
    if not target_path.is_dir():
        print(f"Error: '{folder_path}' is not a directory.")
        return

    print(f"\nScanning: {target_path}")
    if dry_run:
        print("--- DRY RUN MODE (No files will be moved) ---")
    
    files_moved = 0

    # 2. Scan files
    for item in target_path.iterdir():
        if item.is_file():
            # Get extension (e.g., .jpg) in lowercase
            ext = item.suffix.lower()
            
            # 3. Find matching rule
            destination_folder = "Other"  # Default folder if no match
            
            for folder, extensions in RULES.items():
                if ext in extensions:
                    destination_folder = folder
                    break
                
            # 4. Define destination
            dest_dir = target_path / destination_folder
            
            if dry_run:
                # Just print what would happen
                print(f"[Move] {item.name} -> {dest_dir}/")
                files_moved += 1
            else:
                # REAL EXECUTION
                # Create folder if it doesn't exist
                dest_dir.mkdir(exist_ok=True)
                
                # Move the file
                shutil.move(str(item), str(dest_dir / item.name))
                print(f"[Moved] {item.name} -> {dest_dir}/")
                files_moved += 1

    print(f"\nSummary: {files_moved} files identified.")

def main():
    parser = argparse.ArgumentParser(description="Organize files into folders based on type")
    parser.add_argument("path", type=str, help="Path to the directory to organize")
    parser.add_argument("--execute", action="store_true", help="Actually move files (Default is dry run)")
    
    args = parser.parse_args()

    # If --execute is passed, dry_run is False. Otherwise, it's True.
    is_dry_run = not args.execute

    organize_folder(args.path, dry_run=is_dry_run)

if __name__ == "__main__":
    main()
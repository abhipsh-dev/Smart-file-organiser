"""
System File Organiser for Windows
A Python automation tool that automatically organizes messy folders
by identifying files and moving them into appropriate directories.
Now with UNDO functionality!
"""

import os
import shutil
import sys
from pathlib import Path
from datetime import datetime
import json


# Define file type categories
FILE_TYPES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg'],
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx'],
    'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'],
    'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz'],
    'Code': ['.py', '.js', '.html', '.css', '.json', '.xml', '.yml', '.yaml', '.md', '.cpp', '.java', '.c', '.h'],
    'Executables': ['.exe', '.msi', '.dmg', '.pkg', '.deb', '.rpm'],
}


def get_file_category(file_extension):
    """Return the category for a given file extension."""
    file_extension = file_extension.lower()
    for category, extensions in FILE_TYPES.items():
        if file_extension in extensions:
            return category
    return 'Others'


def write_organization_log(target_directory, operations):
    """Write a log of the organization operation for potential undo."""
    log_data = {
        "timestamp": datetime.now().isoformat(),
        "target_directory": str(Path(target_directory).absolute()),
        "operations": operations
    }
    log_path = Path(target_directory) / "organization_log.json"
    try:
        with open(log_path, 'w') as f:
            json.dump(log_data, f, indent=2)
        return True
    except Exception as e:
        print(f"Warning: Could not write organization log: {e}")
        return False


def read_organization_log(target_directory):
    """Read the organization log from the target directory."""
    log_path = Path(target_directory) / "organization_log.json"
    if not log_path.exists():
        return None
    try:
        with open(log_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error reading organization log: {e}")
        return None


def organize_files(directory_path, organize_by_date=False, detect_duplicates=False):
    """Organize files in the given directory."""
    directory = Path(directory_path)

    if not directory.exists():
        print(f"Error: Directory '{directory_path}' does not exist.")
        return False

    if not directory.is_dir():
        print(f"Error: '{directory_path}' is not a directory.")
        return False

    print(f"Organizing files in: {directory.absolute()}")
    print("=" * 50)

    # Counters for reporting
    moved_count = 0
    skipped_count = 0
    error_count = 0

    # Track processed files for duplicate detection
    processed_files = {} if detect_duplicates else None

    # Log of operations for undo
    operations = []

    # Iterate through all items in the directory
    for item in directory.iterdir():
        # Skip directories and hidden files
        if item.is_dir() or item.name.startswith('.'):
            skipped_count += 1
            continue

        # Get file extension
        file_extension = item.suffix

        # Determine category
        category = get_file_category(file_extension)

        # Create category directory if it doesn't exist
        category_dir = directory / category
        category_dir.mkdir(exist_ok=True)

        # Optional: Organize by date (year/month)
        if organize_by_date:
            # Get file modification time
            mod_time = item.stat().st_mtime
            mod_date = datetime.fromtimestamp(mod_time)
            year_month_dir = category_dir / f"{mod_date.year}" / f"{mod_date.month:02d}"
            year_month_dir.mkdir(parents=True, exist_ok=True)
            destination_dir = year_month_dir
        else:
            destination_dir = category_dir

        # Define destination path
        destination = destination_dir / item.name

        # Handle file name conflicts
        counter = 1
        original_destination = destination
        while destination.exists():
            name_part = item.stem
            extension_part = item.suffix
            destination = destination_dir / f"{name_part}_{counter}{extension_part}"
            counter += 1

        # Optional: Duplicate detection (by file size and name)
        if detect_duplicates and processed_files is not None:
            file_key = (item.name, item.stat().st_size)
            if file_key in processed_files:
                print(f"Skipped duplicate: {item.name}")
                skipped_count += 1
                continue
            processed_files[file_key] = True

        # Move the file
        try:
            shutil.move(str(item), str(destination))
            moved_count += 1
            # Log this operation for undo
            operations.append({
                "original_path": str(item.absolute()),
                "new_path": str(destination.absolute())
            })
            print(f"Moved: {item.name} -> {category}/")
            if organize_by_date:
                rel_path = destination.relative_to(directory)
                print(f"           -> {rel_path}")
        except Exception as e:
            print(f"Error moving {item.name}: {e}")
            error_count += 1

    print("=" * 50)
    print(f"Organization complete!")
    print(f"Files moved: {moved_count}")
    print(f"Items skipped: {skipped_count}")
    if error_count > 0:
        print(f"Errors encountered: {error_count}")

    # Write log if any files were moved
    if operations:
        write_organization_log(directory, operations)
        print(f"[INFO] Organization log written for potential undo")

    return True


def undo_organization(target_directory):
    """Undo a previous organization operation using the log file."""
    directory = Path(target_directory)

    if not directory.exists():
        print(f"Error: Directory '{target_directory}' does not exist.")
        return False

    if not directory.is_dir():
        print(f"Error: '{target_directory}' is not a directory.")
        return False

    # Read the log file
    log_data = read_organization_log(directory)
    if log_data is None:
        print(f"No organization log found in '{target_directory}'.")
        print("Nothing to undo.")
        return False

    # Show what will be undone
    print(f"Found organization log from: {log_data['timestamp']}")
    print(f"Target directory: {log_data['target_directory']}")
    print(f"Number of files to move back: {len(log_data['operations'])}")
    print()

    # Ask for confirmation
    response = input("Are you sure you want to undo this organization? (y/N): ").strip().lower()
    if response not in ['y', 'yes']:
        print("Undo cancelled.")
        return False

    print("\nUndoing organization...")
    print("=" * 50)

    # Counters for reporting
    restored_count = 0
    skipped_count = 0
    error_count = 0

    # Process each operation in the log
    for op in log_data['operations']:
        original_path = Path(op['original_path'])
        new_path = Path(op['new_path'])

        # Check if the file exists at the new location (where it was moved to)
        if not new_path.exists():
            print(f"Skipped (not found at new location): {new_path.name}")
            skipped_count += 1
            continue

        # Check if the original location already exists (would cause overwrite)
        if original_path.exists():
            print(f"Skipped (original location already exists): {original_path.name}")
            skipped_count += 1
            continue

        # Ensure the original directory exists
        original_path.parent.mkdir(parents=True, exist_ok=True)

        # Move the file back to its original location
        try:
            shutil.move(str(new_path), str(original_path))
            restored_count += 1
            print(f"Restored: {new_path.name} -> {original_path.parent.name}/")
        except Exception as e:
            print(f"Error restoring {new_path.name}: {e}")
            error_count += 1

    print("=" * 50)
    print(f"Undo complete!")
    print(f"Files restored: {restored_count}")
    print(f"Items skipped: {skipped_count}")
    if error_count > 0:
        print(f"Errors encountered: {error_count}")

    # Remove the log file after successful undo
    log_path = directory / "organization_log.json"
    try:
        log_path.unlink(missing_ok=True)
        print("[INFO] Organization log removed after successful undo")
    except Exception as e:
        print(f"Warning: Could not remove organization log: {e}")

    return True


def main():
    """Main function to run the file organizer."""
    print("System File Organiser")
    print("=" * 30)
    print("A Python automation tool to organize messy folders")
    print("Now with UNDO functionality!")
    print()

    # Check for undo command line argument
    if len(sys.argv) > 1:
        if sys.argv[1] == '--undo':
            # Undo mode: ask for directory
            default_dir = os.getcwd()
            target_directory = input(f"Enter the directory that was organized [{default_dir}]: ").strip()

            # Use default if empty
            if not target_directory:
                target_directory = default_dir

            # Remove quotes if present
            if target_directory.startswith('"') and target_directory.endswith('"'):
                target_directory = target_directory[1:-1]
            elif target_directory.startswith("'") and target_directory.endswith("'"):
                target_directory = target_directory[1:-1]

            if not target_directory:
                print("Error: No directory specified.")
                return

            undo_organization(target_directory)
            return
        else:
            # Normal organization mode with directory argument
            target_directory = sys.argv[1]
    else:
        # Normal organization mode: use current directory or ask
        target_directory = os.getcwd()

    # Show what will be organized
    print(f"Target directory: {target_directory}")

    # Ask for optional features
    print("\nOptional features:")
    organize_by_date = input("Organize by date (year/month)? (y/N): ").strip().lower() in ['y', 'yes']
    detect_duplicates = input("Detect and skip duplicates? (y/N): ").strip().lower() in ['y', 'yes']

    print(f"\nTarget directory: {target_directory}")
    if organize_by_date:
        print("Will organize by date (year/month subfolders)")
    if detect_duplicates:
        print("Will detect and skip duplicate files")

    response = input("\nDo you want to organize files in this directory? (y/N): ").strip().lower()

    if response not in ['y', 'yes']:
        print("Operation cancelled.")
        return
        sys.exit(0)

    # Organize files
    success = organize_files(target_directory, organize_by_date, detect_duplicates)

    if success:
        print("\n[SUCCESS] File organization completed successfully!")
        print("[TIP] You can undo this operation later by running:")
        print(f"      python system_file_organiser.py --undo")
        print(f"      (You will be prompted to enter the directory that was organized)")
        sys.exit(0)
    else:
        print("\n[ERROR] File organization failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()


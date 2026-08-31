<<<<<<< HEAD
# System File Organiser for Windows

A Python automation tool that automatically organizes messy folders by identifying files and moving them into appropriate directories.

## Features

- **Automatic File Organization**: Sorts files into categories (Images, Documents, Videos, etc.)
- **Date-Based Organization**: Optional year/month subfolder creation
- **Duplicate Detection**: Optionally skips files with identical name and size
- **UNDO Functionality**: Easily reverse organization operations
- **Safe Operations**: 
  - Skips directories and hidden files
  - Handles filename conflicts automatically
  - Continues on errors (doesn't halt entire process)
  - Detailed logging and reporting

## Usage

### Basic Usage

```bash
# Organize current directory
python system_file_organiser.py

# Organize specific directory
python system_file_organiser.py "C:\Users\YourName\Downloads"

# Organize with quotes (for paths with spaces)
python system_file_organiser.py "D:\My Files\Documents"
```

### Interactive Prompts

When you run the script, you'll be asked:

1. **Organize by date? (y/N)** 
   - `y`: Creates `Category\Year\Month` folders (e.g., `Images\2026\08`)
   - `N` (default): Places files directly in `Category` folder

2. **Detect and skip duplicates? (y/N)**
   - `y`: Skips files with identical name+size 
   - `N` (default): Processes all files (may rename duplicates with `_counter`)

3. **Do you want to organize files in this directory? (y/N)**
   - Final confirmation - type `y` to proceed

### Undoing Organization

If you want to reverse an organization operation:

```bash
python system_file_organiser.py --undo
```

You'll be prompted to enter the directory that was organized (defaults to current directory).

## Example Workflow

**Organize your Downloads folder:**
```
C:\> python system_file_organiser.py "%USERPROFILE%\Downloads"

System File Organiser
==============================
A Python automation tool to organize messy folders
Now with UNDO functionality!

Target directory: C:\Users\Alex\Downloads

Optional features:
Organize by date (year/month)? (y/N): y
Detect and skip duplicates? (y/N): n

Target directory: C:\Users\Alex\Downloads
Will organize by date (year/month subfolders)

Do you want to organize files in this directory? (y/N): y
Organizing files in: C:\Users\Alex\Downloads
==================================================
Moved: vacation_photo.jpg -> Images\2026\08\
Moved: report.pdf -> Documents\2026\08\
Moved: script.py -> Code\2026\08\
Moved: movie.mp4 -> Videos\2026\08==
==================================================
Organization complete!
Files moved: 42
Items skipped: 5
Errors encountered: 0

[SUCCESS] File organization completed successfully!
[TIP] You can undo this operation later by running:
      python system_file_organiser.py --undo
```

**Later, if you change your mind:**
```
C:\> python system_file_organiser.py --undo
Enter the directory that was organized [C:\]: C:\Users\Alex\Downloads

Found organization log from: 2026-08-29T14:30:22.123456
Target directory: C:\Users\Alex\Downloads
Number of files to move back: 42

Are you sure you want to undo this organization? (y/N): y

Undoing organization...
==================================================
Restored: vacation_photo.jpg -> Images/
Restored: report.pdf -> Documents/
Restored: script.py -> Code/
Restored: movie.mp4 -> Videos/
==================================================
Undo complete!
Files restored: 42
Items skipped: 0
Errors encountered: 0
[INFO] Organization log removed after successful undo
```

## Category Mapping

The organizer recognizes these file types:

- **Images**: `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.webp`, `.svg`
- **Documents**: `.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.xls`, `.xlsx`, `.ppt`, `.pptx`
- **Videos**: `.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`, `.flv`, `.webm`, `.m4v`
- **Audio**: `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.wma`, `.m4a`
- **Archives**: `.zip`, `.rar`, `.7z`, `.tar`, `.gz`, `.bz2`, `.xz`
- **Code**: `.py`, `.js`, `.html`, `.css`, `.json`, `.xml`, `.yml`, `.yaml`, `.md`, `.cpp`, `.java`, `.c`, `.h`
- **Executables**: `.exe`, `.msi`, `.dmg`, `.pkg`, `.deb`, `.rpm`
- **Others**: Any unrecognized extension

## Safety Notes

✅ **Safe to use:**
- Only moves files (never deletes)
- Skips directories and hidden files automatically
- Shows what it's doing before moving anything
- Requires explicit confirmation before starting
- Undo feature available to reverse operations

⚠️ **Precautions:**
- Always test first on a sample folder with non-critical files
- Know what "Others" means (unrecognized extensions)
- Date organization uses file's modification time
- Duplicate detection checks `(filename, filesize)`
- Files currently in use by other programs may cause errors

## Requirements

- Python 3.x
- Windows operating system (though may work on other systems)
- No additional packages required (uses standard library)

## Tips

1. **Test first**: Try on a temporary folder with dummy files
2. **Use quotes**: Around paths with spaces: `"C:\My Files\Documents"`
3. **Know your path**: Use `%USERPROFILE%` shortcut: `%USERPROFILE%\Downloads`
4. **Start outside**: Run organizer from outside the directory you're organizing
5. **Keep the log**: Don't delete `organization_log.json` if you might want to undo

## Troubleshooting

- **"Python not found"**: Install Python from [python.org](https://python.org) and check "Add to PATH"
- **"Access denied"**: Run Command Prompt as Administrator, or choose accessible directory
- **Files not moving**: Check if files are open/in-use by other programs
- **Want to undo?**: Use `python system_file_organiser.py --undo`

---

*Organize your files with confidence - knowing you can always undo if needed!*
=======
# -Smart-file-organiser
>>>>>>> 1d4104a531fa39008a1a501939cba62275cba4d6

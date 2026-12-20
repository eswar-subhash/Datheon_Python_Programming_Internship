"""Automated File Organizer & Cleanup Utility.

Scans a directory (default: your Downloads folder), sorts every file into a
category subfolder by extension (Documents, Images, Videos, Archives, Code,
plus Others for unknown types), and prints a summary.

Safe by design:
  * naming collisions are resolved by renaming (report.pdf -> report_1.pdf),
    so no file is ever overwritten
  * permission errors and other OS errors are logged and skipped
  * only files directly inside the folder are moved; existing subfolders and
    this script are left alone
  * --dry-run shows what would happen without moving anything

Usage:
    python organizer.py                  # organize ~/Downloads
    python organizer.py "C:/some/folder" # organize a specific folder
    python organizer.py --dry-run        # preview only
"""

import argparse
import logging
import os
import shutil
import sys
from collections import Counter
from pathlib import Path

EXTENSION_MAP = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls",
                  ".xlsx", ".csv", ".ppt", ".pptx", ".md"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp",
               ".tiff", ".ico"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp",
             ".h", ".json", ".xml", ".sh", ".ipynb", ".sql"},
}
FALLBACK_CATEGORY = "Others"
LOG_NAME = "organizer.log"  # written next to this script, never moved

# Reverse lookup: extension -> category
EXT_TO_CATEGORY = {ext: cat for cat, exts in EXTENSION_MAP.items() for ext in exts}

log = logging.getLogger("organizer")


def setup_logging(log_file):
    log.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s  %(levelname)-7s %(message)s", "%H:%M:%S")
    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(fmt)
    log.addHandler(console)
    if log_file:
        try:
            fh = logging.FileHandler(log_file, encoding="utf-8")
            fh.setFormatter(fmt)
            log.addHandler(fh)
        except OSError as e:
            log.warning("Could not create log file %s: %s", log_file, e)


def category_for(filename):
    return EXT_TO_CATEGORY.get(Path(filename).suffix.lower(), FALLBACK_CATEGORY)


def unique_destination(dest_dir, filename):
    """Return a path in dest_dir that does not exist yet (name, name_1, name_2...)."""
    candidate = dest_dir / filename
    if not candidate.exists():
        return candidate
    stem, suffix = Path(filename).stem, Path(filename).suffix
    counter = 1
    while True:
        candidate = dest_dir / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize(folder, dry_run=False):
    """Organize `folder`. Returns (moved Counter by category, error count, skipped count)."""
    moved = Counter()
    errors = 0
    skipped = 0
    this_script = Path(__file__).resolve()

    try:
        with os.scandir(folder) as entries:
            files = [e for e in entries if e.is_file(follow_symlinks=False)]
    except (PermissionError, FileNotFoundError, NotADirectoryError) as e:
        log.error("Cannot read folder %s: %s", folder, e)
        return moved, 1, 0

    for entry in sorted(files, key=lambda e: e.name.lower()):
        source = Path(entry.path)
        if (source.resolve() == this_script or entry.name == LOG_NAME
                or entry.name.startswith(".")):
            skipped += 1
            continue

        category = category_for(entry.name)
        dest_dir = Path(folder) / category
        try:
            if not dry_run:
                dest_dir.mkdir(exist_ok=True)
            destination = unique_destination(dest_dir, entry.name)
            if destination.name != entry.name:
                log.info("Name collision: %s -> %s", entry.name, destination.name)
            if dry_run:
                log.info("[dry-run] %s -> %s/%s", entry.name, category, destination.name)
            else:
                shutil.move(str(source), str(destination))
                log.info("Moved %s -> %s/%s", entry.name, category, destination.name)
            moved[category] += 1
        except PermissionError:
            log.error("Permission denied, skipped: %s", entry.name)
            errors += 1
        except FileExistsError:
            log.error("Destination already exists, skipped: %s", entry.name)
            errors += 1
        except OSError as e:
            log.error("Could not move %s: %s", entry.name, e)
            errors += 1
    return moved, errors, skipped


def print_summary(folder, moved, errors, skipped, dry_run):
    total = sum(moved.values())
    verb = "would be moved" if dry_run else "moved"
    print("\n" + "=" * 42)
    print("ORGANIZER SUMMARY" + (" (DRY RUN)" if dry_run else ""))
    print("=" * 42)
    print(f"Folder : {folder}")
    for category in list(EXTENSION_MAP) + [FALLBACK_CATEGORY]:
        if moved[category]:
            print(f"  {category:<10} {moved[category]:>4} file(s)")
    print("-" * 42)
    print(f"Total files {verb}: {total}")
    print(f"Skipped (hidden/script): {skipped}")
    print(f"Errors: {errors}")


def main():
    parser = argparse.ArgumentParser(description="Organize a folder by file type.")
    parser.add_argument("folder", nargs="?", default=str(Path.home() / "Downloads"),
                        help="folder to organize (default: ~/Downloads)")
    parser.add_argument("--dry-run", action="store_true",
                        help="show what would be moved without moving anything")
    args = parser.parse_args()

    folder = Path(args.folder).expanduser().resolve()
    log_file = None if args.dry_run else Path(__file__).resolve().parent / LOG_NAME
    setup_logging(log_file)

    if not folder.is_dir():
        log.error("Not a valid folder: %s", folder)
        sys.exit(1)

    log.info("Organizing %s%s", folder, " (dry run)" if args.dry_run else "")
    moved, errors, skipped = organize(folder, args.dry_run)
    print_summary(folder, moved, errors, skipped, args.dry_run)


if __name__ == "__main__":
    main()
# Datheon Python Programming Internship

This repository contains my Python projects developed during the **Datheon Python Programming Internship – Batch 01**.

The projects demonstrate practical Python programming skills through games, portfolio tracking utilities, file automation, and other hands-on applications.

---

## Task 1: Hangman Game

A terminal-based Hangman game developed using Python.

### Features
- Random word selection
- ASCII Hangman graphics
- Letter guessing system
- Tracks incorrect guesses
- Prevents repeated guesses
- Win and loss detection
- Option to play again
- Custom word list support
- Handles invalid inputs

### Technologies Used
- Python 3
- Random module
- OS module
- Sys module

### How to Run

```bash
python Task-1-Hangman/hangman.py
```

---

## Task 2: Stock Portfolio Performance Tracker

A Python-based stock portfolio tracking utility that calculates investment performance and generates a detailed CSV report.

### Features
- Enter stock ticker symbols, purchase prices, and share quantities.
- Validate ticker symbols using an S&P 500 dataset when available.
- Retrieve live stock prices using the optional yfinance library.
- Support sample stock prices through a CSV file.
- Allow manual entry of current stock prices.
- Calculate total invested capital.
- Calculate current portfolio market value.
- Calculate individual profit and loss in dollars and percentages.
- Handle repeated purchases using weighted average purchase prices.
- Display a formatted portfolio performance report.
- Identify the best and worst performing stocks.
- Export portfolio results to a CSV file.

### Technologies Used
- Python 3
- CSV Module
- OS Module
- Datetime Module
- yfinance (Optional)

### Project Files
- `portfolio.py` – Main application.
- `prices.csv` – Sample stock price dataset.
- `sp500.csv` – S&P 500 company dataset.
- `portfolio_summary.csv` – Generated portfolio report.

### How to Run

```bash
python Task-2-Portfolio-Tracker/portfolio.py
```

### Output

The program generates `portfolio_summary.csv`, containing individual stock performance and overall portfolio results.

---

## Task 3: Automated File Organizer & Cleanup Utility

A Python-based file organization utility that automatically sorts files in a selected directory into category-based subfolders according to their file extensions.

The application supports a default Downloads directory, custom directory selection, and dry-run mode for previewing file movements.

### Features
- Automatically scan and organize files in a selected directory.
- Sort files based on their extensions.
- Create category folders automatically.
- Organize files into Documents, Images, Videos, Archives, Code, and Others.
- Support custom directory paths.
- Provide a dry-run mode to preview file movements without modifying files.
- Handle filename collisions by renaming files instead of overwriting existing files.
- Skip existing subfolders, hidden files, and the organizer script itself.
- Handle PermissionError, FileExistsError, and other operating system errors.
- Log operations to the console and `organizer.log`.
- Display a summary of files moved in each category.

### Technologies Used
- Python 3
- OS Module
- Shutil Module
- Pathlib Module

### How to Run

**1. Organize the default Downloads folder**

```bash
python organizer.py
```

**2. Organize a specific directory**

```bash
python organizer.py "C:/path/folder"
```

**3. Preview changes without moving files**

```bash
python organizer.py --dry-run
```

### File Categories

| Category | Description |
|---|---|
| Documents | PDF, DOCX, TXT and other document files |
| Images | JPG, PNG, JPEG and other image files |
| Videos | MP4, MKV, AVI and other video files |
| Archives | ZIP, RAR, 7Z and other archive files |
| Code | PY, HTML, CSS, JS and other code files |
| Others | Files with unrecognized extensions |

### Safety Features
- Existing files are never intentionally overwritten.
- Filename conflicts are resolved by generating unique filenames.
- Dry-run mode allows users to preview operations.
- Hidden files and existing directories are left untouched.
- File operation errors are logged and skipped.
- Operations are recorded in `organizer.log`.

---

## Technologies & Concepts Covered

- Python Programming
- Data Structures
- File Handling
- CSV Data Processing
- Exception Handling
- External Python Libraries
- Command-Line Applications
- File System Automation
- Directory and Path Management
- Logging
- Data Processing and Calculations

---

## Internship Information

- **Organization:** Datheon Academy
- **Program:** Python Programming Internship
- **Batch:** 01
- **Duration:** 4 Weeks

---

## Author

**Eswar Subhash**

B.Tech Computer Science and Engineering  
Lendi Institute of Engineering and Technology

---

*Developed as part of the Datheon Python Programming Internship – Batch 01.*
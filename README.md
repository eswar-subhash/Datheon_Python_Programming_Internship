# Datheon Python Programming Internship

This repository contains my Python projects developed during the **Datheon Python Programming Internship – Batch 01**.

The projects demonstrate practical Python programming skills through games, portfolio tracking utilities, file automation, and interactive terminal applications.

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

**Organize the default Downloads folder:**

```bash
python Task-3-File-Organizer/organizer.py
```

**Organize a specific directory:**

```bash
python Task-3-File-Organizer/organizer.py "C:/path/folder"
```

**Preview changes without moving files:**

```bash
python Task-3-File-Organizer/organizer.py --dry-run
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
- Existing files are not intentionally overwritten.
- Filename conflicts are resolved using unique filenames.
- Dry-run mode allows users to preview operations.
- Hidden files and existing directories are left untouched.
- File operation errors are logged and skipped.
- Operations are recorded in `organizer.log`.

---

## Task 4: Rule-Based Interactive Terminal Assistant

A Python-based rule-driven customer support chatbot that answers user questions using a JSON FAQ dataset, regular expressions, and keyword matching.

The chatbot provides contextual responses to common queries and supports multiple intents within a single message.

### Features
- Interactive terminal-based conversation.
- Load frequently asked questions and answers from `sample_faq.json`.
- Normalize user input by converting text to lowercase and removing punctuation.
- Recognize greetings and exit commands.
- Use regular expressions to identify common query patterns.
- Handle business hours, submissions, and certificate-related queries.
- Apply keyword overlap scoring to match user questions against FAQ entries.
- Support multi-intent matching and return multiple relevant answers.
- Provide helpful fallback responses for unrecognized queries.
- Suggest relevant questions when no confident match is found.
- Maintain a structured conversational state.
- Handle missing or invalid JSON files gracefully.
- Handle empty input, Ctrl+C, and Ctrl+D without unexpected crashes.

### Technologies Used
- Python 3
- re Module
- json Module

### Project Files
- `chatbot.py` – Main chatbot application.
- `sample_faq.json` – FAQ questions and answers dataset.

### How to Run

Navigate to the Task 4 directory and execute:

```bash
python chatbot.py
```

### How It Works

1. **Input Normalization:** Converts user input to lowercase, removes punctuation, and normalizes whitespace.
2. **Exit and Greeting Detection:** Handles greetings and exit commands before processing other queries.
3. **Regex Intent Matching:** Uses regular expression patterns to identify specific query types.
4. **Keyword Matching:** Calculates keyword overlap scores to match user messages against FAQ questions.
5. **Multi-Intent Recognition:** Identifies multiple matching topics and returns their corresponding answers.
6. **Fallback Handling:** Provides polite fallback messages and suggested questions for low-confidence queries.

### Conversational State Flow

```text
GREETING
    |
    v
LISTENING
    |
    v
INTENT IDENTIFICATION
    |
    v
RESOLVED
    |
    v
LISTENING
    |
    v
EXIT
```

### Error Handling
- Handles missing FAQ datasets.
- Handles invalid JSON formatting.
- Handles empty user input.
- Handles keyboard interruption (Ctrl+C).
- Handles end-of-file input (Ctrl+D).

### Extending the Chatbot

New FAQ entries can be added to `sample_faq.json` using the following structure:

```json
{
    "question": "Your question here",
    "answer": "Your answer here"
}
```

New regular expression patterns can also be added to `INTENT_PATTERNS` in `chatbot.py` to recognize additional query variations.

---

## Technologies & Concepts Covered

- Python Programming
- Data Structures
- File Handling
- CSV Data Processing
- JSON Data Processing
- Regular Expressions
- Exception Handling
- External Python Libraries
- Command-Line Applications
- File System Automation
- Directory and Path Management
- Logging
- Keyword Matching
- Rule-Based Intent Recognition
- Conversational State Management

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
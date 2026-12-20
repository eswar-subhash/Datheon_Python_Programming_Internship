# Datheon Python Programming Internship

This repository contains my Python projects developed during the **Datheon Python Programming Internship – Batch 01**.

The repository showcases practical Python programming skills through games, utilities, automation scripts, and other hands-on projects.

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

## Task 2: Stock Portfolio Performance Tracker

A Python-based utility that tracks stock investments, calculates portfolio performance, and generates a CSV summary.

### Features
- Enter stock ticker symbols, purchase prices, and share quantities.
- Validate stock symbols using an S&P 500 dataset when available.
- Retrieve live stock prices using the optional yfinance library.
- Support sample stock prices through CSV files.
- Allow manual entry of current stock prices.
- Calculate total invested capital and current portfolio value.
- Calculate individual profit/loss in dollars and percentages.
- Handle repeated purchases using weighted average purchase prices.
- Display a formatted portfolio performance report.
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

### How to Run

```bash
python task2_portfolio_tracker/portfolio.py
```

### Output

The program generates `portfolio_summary.csv`, containing individual stock performance and overall portfolio results.

## Technologies & Concepts Covered

- Python Programming
- Data Structures
- File Handling
- CSV Data Processing
- Exception Handling
- External Python Libraries
- Financial Calculations
- Command-Line Applications

## Internship Information

- **Organization:** Datheon Academy
- **Program:** Python Programming Internship
- **Batch:** 01
- **Duration:** 4 Weeks

## Author

**Eswar Subhash**

B.Tech Computer Science and Engineering  
Lendi Institute of Engineering and Technology

---

*Developed as part of the Datheon Python Programming Internship.*
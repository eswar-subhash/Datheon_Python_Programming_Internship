#!/usr/bin/env python3
"""Terminal Hangman with ASCII gallows art.

Usage:
    python hangman.py              # uses words.txt next to this script
    python hangman.py my_words.txt # uses a custom word list

Only the standard library is used.
"""

import os
import random
import sys

MAX_MISTAKES = 6
MIN_WORD_LEN = 4
DEFAULT_WORDS = ["python", "gallows", "keyboard", "terminal", "algorithm",
                 "variable", "function", "developer", "compiler", "network"]

# One drawing per number of mistakes (0..6).
STAGES = [
    r"""
      +---+
      |   |
          |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
          |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========""",
    r"""
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========""",
]

VICTORY_BANNER = r"""
  __   _____  _   _  __        _____ _   _ _
  \ \ / / _ \| | | | \ \      / /_ _| \ | | |
   \ V / | | | | | |  \ \ /\ / / | ||  \| | |
    | || |_| | |_| |   \ V  V /  | || |\  |_|
    |_| \___/ \___/     \_/\_/  |___|_| \_(_)
"""

DEFEAT_BANNER = r"""
   ____    _    __  __ _____    _____     _______ ____
  / ___|  / \  |  \/  | ____|  / _ \ \   / / ____|  _ \
 | |  _  / _ \ | |\/| |  _|   | | | \ \ / /|  _| | |_) |
 | |_| |/ ___ \| |  | | |___  | |_| |\ V / | |___|  _ <
  \____/_/   \_\_|  |_|_____|  \___/  \_/  |_____|_| \_\
"""


def load_words(path):
    """Load alphabetic words of a sensible length; fall back to a built-in list."""
    try:
        with open(path, encoding="utf-8") as f:
            words = [w.strip().lower() for w in f]  # strip() also removes '\r'
    except OSError:
        return DEFAULT_WORDS
    words = [w for w in words if w.isalpha() and len(w) >= MIN_WORD_LEN]
    return words or DEFAULT_WORDS


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def masked(word, guessed):
    return " ".join(c.upper() if c in guessed else "_" for c in word)


def draw(word, guessed, mistakes, message=""):
    clear_screen()
    print("=" * 40)
    print("            H A N G M A N")
    print("=" * 40)
    print(STAGES[mistakes])
    print()
    print("  Word:  ", masked(word, guessed))
    print()
    wrong = sorted(g for g in guessed if g not in word)
    print("  Wrong guesses: ", " ".join(l.upper() for l in wrong) or "-")
    print("  Guessed so far:", " ".join(l.upper() for l in sorted(guessed)) or "-")
    print(f"  Attempts left: {MAX_MISTAKES - mistakes}/{MAX_MISTAKES}")
    print()
    if message:
        print("  >>", message)
        print()


def play(words):
    word = random.choice(words)
    guessed = set()
    mistakes = 0
    message = "Guess a letter!"

    while mistakes < MAX_MISTAKES and not set(word) <= guessed:
        draw(word, guessed, mistakes, message)
        try:
            raw = input("  Your guess: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n  Bye!")
            sys.exit(0)

        if len(raw) != 1 or not raw.isalpha():
            message = "Please enter a single letter (A-Z)."
        elif raw in guessed:
            message = f"You already guessed '{raw.upper()}'. No penalty - try another."
        else:
            guessed.add(raw)
            if raw in word:
                count = word.count(raw)
                message = f"Nice! '{raw.upper()}' appears {count} time{'s' if count > 1 else ''}."
            else:
                mistakes += 1
                message = f"Sorry, no '{raw.upper()}' in the word."

    won = set(word) <= guessed
    draw(word, guessed, mistakes)
    if won:
        print(VICTORY_BANNER)
        print(f"  You guessed it: {word.upper()}")
        print(f"  Mistakes made: {mistakes}/{MAX_MISTAKES}")
    else:
        print(DEFEAT_BANNER)
        print(f"  The word was: {word.upper()}")
    print()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "words.txt")
    words = load_words(path)

    while True:
        play(words)
        again = input("  Play again? (y/n): ").strip().lower()
        if again != "y":
            print("  Thanks for playing!")
            break


if __name__ == "__main__":
    main()
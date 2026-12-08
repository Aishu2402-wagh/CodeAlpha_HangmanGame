# CodeAlpha Hangman Game

A clean, console-based **Hangman Game** built in Python as Task 1 of the **CodeAlpha Python Programming Internship**.

## Project Description

This project implements the classic word-guessing game **Hangman** in the terminal. A secret word is chosen at random from a predefined list of 5 words, and the player tries to uncover it one letter at a time before running out of 6 allowed incorrect guesses.

## Features

- **5 Predefined Words**: Randomly chooses from `["python", "coding", "string", "module", "github"]` using Python's `random` module.
- **6-Attempt Limit & ASCII Art**: Displays progressive ASCII Hangman stages for 0 to 6 wrong guesses.
- **Live Game State**: Shows masked word progress (`p _ _ _ o _`), sorted guessed letters, and remaining attempts after every turn.
- **Input Validation & Repeat Guard**: Rejects empty inputs, multi-letter strings, numbers/symbols, and repeated guesses without penalizing attempts.
- **Win / Loss & Replay Loop**: Displays clear win/loss results, tracks session scoreboard (Wins / Losses), and prompts the user to play again.
- **Modular Structure**: Organized into clean, single-purpose functions with docstrings and unit tests.

## Technologies Used

- **Language**: Python 3.8+ (tested on Python 3.12.10)
- **Standard Library Modules**: `random`, `typing`, `unittest`

## Installation Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/Aishu2402-wagh/CodeAlpha_HangmanGame.git
   cd CodeAlpha_HangmanGame
   ```
2. Ensure Python 3.8 or higher is installed:
   ```bash
   python --version
   ```
3. *(Optional)* No third-party packages are required (`requirements.txt` uses standard library only).

## How to Run the Project

Run the game:
```bash
python main.py
```

Run the unit tests:
```bash
python -m unittest discover -s tests -v
```

## Sample Output

```text
================================================
         CODEALPHA HANGMAN GAME
================================================
Guess the secret word one letter at a time.
You have 6 incorrect guesses allowed. Good luck!
------------------------------------------------

       +---+
       |   |
           |
           |
           |
           |
    =========

Word:              _ _ _ _ _ _
Guessed letters:   None
Remaining attempts: 6 / 6
------------------------------------------------
Enter a letter to guess: 1
[!] Invalid input. Numbers and symbols are not allowed.
Enter a letter to guess: ab
[!] Please enter a single letter (a-z).
Enter a letter to guess: p
[+] Good guess! 'p' is in the word.
...
Word:              p y t h o n
Guessed letters:   h, n, o, p, t, y, z
Remaining attempts: 5 / 6
------------------------------------------------
*** CONGRATULATIONS! You guessed the word 'PYTHON'! ***
Incorrect guesses used: 1 / 6

Scoreboard -> Wins: 1 | Losses: 0

Would you like to play again? (y/n): n

Thanks for playing CodeAlpha Hangman! Goodbye.
```

## Screenshots

![Hangman Gameplay Demo](screenshots/gameplay_demo.png)

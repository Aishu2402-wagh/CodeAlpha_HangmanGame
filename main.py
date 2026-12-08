"""
CodeAlpha Python Programming Internship - Task 1: Hangman Game
A clean, text-based console Hangman game using Python's standard library.
"""

import random
from typing import List, Optional, Tuple

# Exactly 5 predefined words as specified by the CodeAlpha task scope
PREDEFINED_WORDS: List[str] = ["python", "coding", "string", "module", "github"]

# Maximum number of incorrect guesses allowed before losing
MAX_WRONG_GUESSES: int = 6

# ASCII art stages corresponding to 0 through 6 incorrect guesses
HANGMAN_STAGES: List[str] = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]


def display_banner() -> None:
    """Print the game title and brief rules."""
    print("=" * 48)
    print("         CODEALPHA HANGMAN GAME")
    print("=" * 48)
    print(f"Guess the secret word one letter at a time.")
    print(f"You have {MAX_WRONG_GUESSES} incorrect guesses allowed. Good luck!")
    print("-" * 48)


def choose_word(words: List[str] = PREDEFINED_WORDS) -> str:
    """Select and return a random lowercase word from the predefined word list."""
    if not words:
        raise ValueError("Word list cannot be empty.")
    return random.choice(words).lower()


def get_masked_word(secret_word: str, guessed_letters: List[str]) -> str:
    """Return the secret word with unguessed letters masked by underscores."""
    revealed = [
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    ]
    return " ".join(revealed)


def is_word_guessed(secret_word: str, guessed_letters: List[str]) -> bool:
    """Return True when every letter of secret_word has been guessed."""
    return all(letter in guessed_letters for letter in secret_word)


def display_game_state(
    secret_word: str,
    guessed_letters: List[str],
    wrong_guesses: int,
    max_wrong: int = MAX_WRONG_GUESSES,
) -> None:
    """Render the current Hangman figure, word progress, guessed letters, and attempts."""
    stage_index = min(wrong_guesses, len(HANGMAN_STAGES) - 1)
    print(HANGMAN_STAGES[stage_index])
    print(f"Word:              {get_masked_word(secret_word, guessed_letters)}")
    guessed_display = ", ".join(sorted(guessed_letters)) if guessed_letters else "None"
    print(f"Guessed letters:   {guessed_display}")
    print(f"Remaining attempts: {max_wrong - wrong_guesses} / {max_wrong}")
    print("-" * 48)


def get_valid_guess(guessed_letters: List[str]) -> str:
    """Prompt until the user enters a single new alphabetical letter."""
    while True:
        raw_input_str = input("Enter a letter to guess: ").strip().lower()

        # Ensure exactly one character is provided
        if len(raw_input_str) != 1:
            print("[!] Please enter a single letter (a-z).")
            continue

        # Ensure the character is a letter
        if not raw_input_str.isalpha():
            print("[!] Invalid input. Numbers and symbols are not allowed.")
            continue

        # Prevent repeated guesses without penalizing the player
        if raw_input_str in guessed_letters:
            print(f"[!] You already guessed '{raw_input_str}'. Try a different letter.")
            continue

        return raw_input_str


def process_guess(
    guess: str,
    secret_word: str,
    guessed_letters: List[str],
    wrong_guesses: int,
) -> Tuple[int, bool]:
    """
    Record the player's guess and return updated (wrong_guesses, is_correct).
    """
    guessed_letters.append(guess)
    if guess in secret_word:
        return wrong_guesses, True
    return wrong_guesses + 1, False


def play_round(secret_word: Optional[str] = None) -> bool:
    """
    Run a single round of Hangman.

    Returns True if the player won, False if the player lost.
    """
    target_word = secret_word.lower() if secret_word else choose_word()
    guessed_letters: List[str] = []
    wrong_guesses: int = 0

    while wrong_guesses < MAX_WRONG_GUESSES and not is_word_guessed(
        target_word, guessed_letters
    ):
        display_game_state(target_word, guessed_letters, wrong_guesses)
        guess = get_valid_guess(guessed_letters)
        wrong_guesses, is_correct = process_guess(
            guess, target_word, guessed_letters, wrong_guesses
        )

        if is_correct:
            print(f"[+] Good guess! '{guess}' is in the word.")
        else:
            print(f"[-] Sorry, '{guess}' is not in the word.")

    # Show final board state at round end
    display_game_state(target_word, guessed_letters, wrong_guesses)

    if is_word_guessed(target_word, guessed_letters):
        print(f"*** CONGRATULATIONS! You guessed the word '{target_word.upper()}'! ***")
        print(f"Incorrect guesses used: {wrong_guesses} / {MAX_WRONG_GUESSES}")
        return True

    print(f"*** GAME OVER! You ran out of attempts. ***")
    print(f"The secret word was: '{target_word.upper()}'")
    return False


def ask_play_again() -> bool:
    """Ask the user if they want to play another round and validate the answer."""
    while True:
        choice = input("\nWould you like to play again? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("[!] Please enter 'y' for yes or 'n' for no.")


def main() -> None:
    """Main entry point for the Hangman game loop."""
    try:
        display_banner()
        wins = 0
        losses = 0

        while True:
            won = play_round()
            if won:
                wins += 1
            else:
                losses += 1

            print(f"\nScoreboard -> Wins: {wins} | Losses: {losses}")

            if not ask_play_again():
                print("\nThanks for playing CodeAlpha Hangman! Goodbye.")
                break
            print("\n" + "=" * 48)
            print("Starting a new round...")
            print("=" * 48)
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame interrupted. Thanks for playing!")


if __name__ == "__main__":
    main()

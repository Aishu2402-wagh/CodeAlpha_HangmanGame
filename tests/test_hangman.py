"""Unit tests for the CodeAlpha Hangman Game."""

import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import main


class TestHangmanGame(unittest.TestCase):
    """Test core game logic, input validation, and round outcomes."""

    def test_exactly_five_predefined_words(self):
        self.assertEqual(len(main.PREDEFINED_WORDS), 5)
        for word in main.PREDEFINED_WORDS:
            self.assertTrue(word.isalpha())
            self.assertEqual(word, word.lower())

    def test_choose_word_returns_from_predefined_list(self):
        for _ in range(20):
            chosen = main.choose_word()
            self.assertIn(chosen, main.PREDEFINED_WORDS)

    def test_choose_word_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            main.choose_word([])

    def test_get_masked_word(self):
        self.assertEqual(main.get_masked_word("python", []), "_ _ _ _ _ _")
        self.assertEqual(main.get_masked_word("python", ["p", "o"]), "p _ _ _ o _")
        self.assertEqual(
            main.get_masked_word("python", list("python")), "p y t h o n"
        )

    def test_is_word_guessed(self):
        self.assertFalse(main.is_word_guessed("coding", ["c", "o", "d"]))
        self.assertTrue(
            main.is_word_guessed("coding", ["c", "o", "d", "i", "n", "g"])
        )

    def test_process_guess_correct_and_wrong(self):
        guessed = []
        wrong, is_correct = main.process_guess("p", "python", guessed, 0)
        self.assertTrue(is_correct)
        self.assertEqual(wrong, 0)
        self.assertEqual(guessed, ["p"])

        wrong, is_correct = main.process_guess("z", "python", guessed, wrong)
        self.assertFalse(is_correct)
        self.assertEqual(wrong, 1)
        self.assertEqual(guessed, ["p", "z"])

    @patch("builtins.input", side_effect=["", "ab", "1", "@", "a", "b"])
    def test_get_valid_guess_rejects_invalid_and_repeats(self, _mock_input):
        guessed = ["a"]
        result = main.get_valid_guess(guessed)
        self.assertEqual(result, "b")

    @patch("builtins.input", side_effect=["c", "o", "d", "i", "n", "g"])
    def test_play_round_win(self, _mock_input):
        won = main.play_round(secret_word="coding")
        self.assertTrue(won)

    @patch("builtins.input", side_effect=["a", "b", "e", "f", "j", "k"])
    def test_play_round_loss_after_six_wrong_guesses(self, _mock_input):
        won = main.play_round(secret_word="python")
        self.assertFalse(won)

    @patch("builtins.input", side_effect=["maybe", "y"])
    def test_ask_play_again_yes(self, _mock_input):
        self.assertTrue(main.ask_play_again())

    @patch("builtins.input", side_effect=["n"])
    def test_ask_play_again_no(self, _mock_input):
        self.assertFalse(main.ask_play_again())


if __name__ == "__main__":
    unittest.main()

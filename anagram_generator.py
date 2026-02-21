from __future__ import annotations

import random
import string
from pathlib import Path

from anagram import load_dictionary_words, valid_dictionary_anagrams

DEFAULT_DICT = Path("twl98.txt")
FALLBACK_DICT = Path("twl98_sample.txt")


def choose_letters() -> str:
    user_input = input(
        "Enter 7 letters, or press Enter to generate 7 random letters: "
    ).strip()

    if not user_input:
        letters = "".join(random.choice(string.ascii_uppercase) for _ in range(7))
        print(f"Random letters selected: {letters}")
        return letters

    letters = user_input.upper()
    if len(letters) != 7 or not letters.isalpha():
        raise ValueError("You must enter exactly 7 alphabetic characters.")
    return letters


def resolve_dictionary_path() -> Path:
    if DEFAULT_DICT.exists():
        return DEFAULT_DICT
    if FALLBACK_DICT.exists():
        print(
            "Warning: twl98.txt not found. Using twl98_sample.txt (demo-only dictionary)."
        )
        return FALLBACK_DICT
    raise FileNotFoundError(
        "No dictionary found. Add TWL98 data to twl98.txt in this folder."
    )


def main() -> None:
    letters = choose_letters()
    dictionary_path = resolve_dictionary_path()
    dictionary_words = load_dictionary_words(dictionary_path)

    matches = valid_dictionary_anagrams(letters, dictionary_words)

    print(f"\nLetters: {letters}")
    print(f"Dictionary: {dictionary_path}")
    print(f"Valid 7-letter anagrams found: {len(matches)}")

    if matches:
        print("\n".join(matches))


if __name__ == "__main__":
    main()

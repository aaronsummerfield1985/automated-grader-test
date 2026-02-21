from __future__ import annotations

from itertools import permutations
from pathlib import Path
from typing import Iterable


def load_dictionary_words(path: str | Path, word_length: int = 7) -> set[str]:
    """Load uppercase words of a specific length from a newline-delimited dictionary file."""
    dictionary_path = Path(path)
    if not dictionary_path.exists():
        raise FileNotFoundError(f"Dictionary file not found: {dictionary_path}")

    words: set[str] = set()
    with dictionary_path.open("r", encoding="utf-8") as dictionary_file:
        for line in dictionary_file:
            cleaned = line.strip().upper()
            if len(cleaned) == word_length and cleaned.isalpha():
                words.add(cleaned)
    return words


def generate_unique_anagrams(letters: str) -> set[str]:
    """Generate all unique full-length anagrams from the supplied letters."""
    normalized = letters.upper()
    if len(normalized) != 7 or not normalized.isalpha():
        raise ValueError("letters must be exactly 7 alphabetic characters")

    return {"".join(chars) for chars in permutations(normalized)}


def valid_dictionary_anagrams(letters: str, dictionary_words: Iterable[str]) -> list[str]:
    """Return sorted anagrams that exist in the supplied dictionary collection."""
    dictionary_set = {word.upper() for word in dictionary_words}
    return sorted(generate_unique_anagrams(letters).intersection(dictionary_set))

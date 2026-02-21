# 7-Letter TWL98 Anagram Generator

This project provides a Python CLI that:

1. Lets the user enter 7 letters (or auto-generates 7 random letters).
2. Generates all full-length unique anagrams.
3. Returns only the anagrams that are present in a TWL98 dictionary file.

## Files

- `anagram_generator.py`: CLI entrypoint.
- `anagram.py`: core anagram and dictionary logic.
- `twl98_sample.txt`: demo dictionary fallback for local testing.

## Usage

```bash
python anagram_generator.py
```

The program looks for `twl98.txt` in the repository root. If it does not exist, it falls back to `twl98_sample.txt` and prints a warning.

To use the real TWL98 dictionary, place it at:

```text
twl98.txt
```

with one word per line.

## Run tests

```bash
python -m pytest -q
```

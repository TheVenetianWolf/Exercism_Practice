"""Translate English text to Pig Latin using vowel and consonant rules."""

VOWELS: frozenset[str] = frozenset("aeiou")
SPECIAL_PREFIXES: tuple[str, ...] = ("xr", "yt")


def _is_consonant(char: str) -> bool:
    """Return True if char is an alphabetic letter outside VOWELS."""
    return char.isalpha() and char not in VOWELS


def _has_consonant_prefix_before(word: str, index: int, *, allow_empty: bool) -> bool:
    """Check whether characters before index are consonants."""
    if index == 0:
        return allow_empty
    if index < 0:
        return False
    return all(_is_consonant(char) for char in word[:index])


def _rotate_with_ay(word: str, split_index: int) -> str:
    """Move word[:split_index] to the end and append 'ay'."""
    return f"{word[split_index:]}{word[:split_index]}ay"


def translate_word(word: str) -> str:
    """Translate a single word to lowercase Pig Latin."""
    if not word:
        return ""

    lower = word.lower()

    # Rule 1: starts with a vowel, "xr", or "yt".
    if lower[0] in VOWELS or lower.startswith(SPECIAL_PREFIXES):
        return f"{lower}ay"

    # Rule 3: zero or more consonants followed by "qu".
    qu_index = lower.find("qu")
    if _has_consonant_prefix_before(lower, qu_index, allow_empty=True):
        return _rotate_with_ay(lower, qu_index + 2)

    # Rule 4: one or more consonants followed by "y".
    y_index = lower.find("y")
    if _has_consonant_prefix_before(lower, y_index, allow_empty=False):
        return _rotate_with_ay(lower, y_index)

    # Rule 2: one or more leading consonants.
    consonant_end = 0
    while consonant_end < len(lower) and _is_consonant(lower[consonant_end]):
        consonant_end += 1

    return _rotate_with_ay(lower, consonant_end)


def translate(text: str) -> str:
    """Translate whitespace-separated words in text to Pig Latin."""
    return " ".join(translate_word(word) for word in text.split())
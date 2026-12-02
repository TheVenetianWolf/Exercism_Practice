VOWELS = set("aeiou")


def _is_consonant(ch: str) -> bool:
    return ch.isalpha() and ch not in VOWELS


def translate_word(word: str) -> str:
    if not word:
        return ""

    lower = word.lower()

    # Rule 1: starts with a vowel, "xr", or "yt"
    if lower[0] in VOWELS or lower.startswith(("xr", "yt")):
        return lower + "ay"

    # Rule 3: zero or more consonants followed by "qu"
    qu_index = lower.find("qu")
    if qu_index != -1 and all(_is_consonant(ch) for ch in lower[:qu_index]):
        split_at = qu_index + 2
        return lower[split_at:] + lower[:split_at] + "ay"

    # Rule 4: one or more consonants followed by "y"
    y_index = lower.find("y")
    if y_index > 0 and all(_is_consonant(ch) for ch in lower[:y_index]):
        return lower[y_index:] + lower[:y_index] + "ay"

    # Rule 2: one or more leading consonants
    i = 0
    while i < len(lower) and _is_consonant(lower[i]):
        i += 1

    return lower[i:] + lower[:i] + "ay"


def translate(text: str) -> str:
    return " ".join(translate_word(word) for word in text.split())
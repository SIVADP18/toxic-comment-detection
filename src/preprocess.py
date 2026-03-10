import re
from textblob import TextBlob


def normalize_numbers(text):
    """
    Convert number substitutions:
    1 -> i
    3 -> e
    4 -> a
    5 -> s
    7 -> t
    0 -> o
    """
    replacements = {
        "1": "i",
        "3": "e",
       "@":"a" ,"4": "a",
        "5": "s",
        "7": "t",
        "0": "o"
    }

    for num, char in replacements.items():
        text = text.replace(num, char)

    return text


def remove_symbol_obfuscation(text):
    """
    Convert:
    st*pid
    st.upid
    stu_pid
    """
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text


def collapse_spaced_letters(text):
    """
    Convert:
    s t u p i d -> stupid
    """
    pattern = r"\b(?:[a-zA-Z]\s+){2,}[a-zA-Z]\b"

    def replacer(match):
        return match.group(0).replace(" ", "")

    return re.sub(pattern, replacer, text)


def remove_repeated_letters(text):
    """
    Convert:
    stuuuuupid -> stupid
    """
    return re.sub(r"(.)\1{2,}", r"\1", text)


def clean_text(text):

    text = text.lower()

    text = normalize_numbers(text)

    text = collapse_spaced_letters(text)

    text = remove_symbol_obfuscation(text)

    text = remove_repeated_letters(text)

    text = re.sub(r"\s+", " ", text).strip()

    corrected = str(TextBlob(text).correct())

    return corrected
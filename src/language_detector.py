from langdetect import detect
from langdetect.lang_detect_exception import LangDetectException


def load_hinglish_words(path="data/hinglish_words.txt"):

    try:
        with open(path, "r") as f:
            return [word.strip() for word in f]
    except:
        return []


hinglish_words = load_hinglish_words()


def detect_language(text):

    text_lower = text.lower()

    # Step 1: Hinglish detection
    for word in hinglish_words:
        if word in text_lower:
            return "hinglish"

    # Step 2: English assumption for short sentences
    if len(text.split()) <= 3:
        return "en"

    # Step 3: Normal language detection
    try:
        return detect(text)

    except LangDetectException:
        return "unknown"
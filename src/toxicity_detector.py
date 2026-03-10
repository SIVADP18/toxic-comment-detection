from detoxify import Detoxify

model = Detoxify("original")


def load_words(path):

    try:
        with open(path, "r") as f:
            return [word.strip() for word in f]
    except:
        return []


english_toxic = load_words("data/toxic_words.txt")
hindi_toxic = load_words("data/hindi_toxic_words.txt")


def predict_toxicity(text):

    text_lower = text.lower()

    # English toxic detection
    for word in english_toxic:
        if word in text_lower:
            return "Toxic Comment", 0.85

    # Hindi/Hinglish toxic detection
    for word in hindi_toxic:
        if word in text_lower:
            return "Toxic Comment", 0.80

    # ML fallback
    results = model.predict(text)

    score = results["toxicity"]

    if score > 0.5:
        return "Toxic Comment", score
    else:
        return "Non-Toxic Comment", score
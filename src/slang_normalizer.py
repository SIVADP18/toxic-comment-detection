import json

# Load slang dictionary
def load_slang_dictionary(path="data/slang_dictionary.json"):
    with open(path, "r") as f:
        slang_dict = json.load(f)
    return slang_dict


# Expand slang words
def normalize_slang(text, slang_dict):
    words = text.split()
    normalized_words = []

    for word in words:
        word_lower = word.lower()

        if word_lower in slang_dict:
            normalized_words.append(slang_dict[word_lower])
        else:
            normalized_words.append(word)

    return " ".join(normalized_words)
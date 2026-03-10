from googletrans import Translator

translator = Translator()

def translate_to_english(text, source_lang):
    if source_lang == "en":
        return text
    
    try:
        translated = translator.translate(text, src=source_lang, dest="en")
        return translated.text
    except Exception:
        return text
from src.language_detector import detect_language
from src.slang_normalizer import load_slang_dictionary, normalize_slang
from src.preprocess import clean_text
from src.toxicity_detector import predict_toxicity


def main():
    print("=== Multilingual Toxic Comment Detection System ===")
    print("Type 'exit' to stop the program.\n")

    slang_dict = load_slang_dictionary()

    while True:
        text = input("Enter comment: ")

        if text.lower() == "exit":
            print("Exiting system...")
            break

        # language detection
        language = detect_language(text)
        print("Detected Language:", language)

        # slang normalization
        text = normalize_slang(text, slang_dict)
        print("After Slang Normalization:", text)

        # text cleaning
        text = clean_text(text)
        print("After Cleaning:", text)

        # toxicity prediction
        label, score = predict_toxicity(text)

        print("\n--- RESULT ---")
        print("Prediction:", label)
        print("Toxicity Score:", round(score, 2))
        print("-" * 40)


if __name__ == "__main__":
    main()
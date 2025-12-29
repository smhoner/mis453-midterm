from transformers import pipeline
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0  # Make detection deterministic

class LanguageAssistant:
    def __init__(self):
        # We use 't5-small' model. It's concise, fast, and capable of:
        # 1. Translation (English -> French, German, Romanian)
        # 2. Summarization (Simple)
        # It's a "Text-to-Text Transfer Transformer".
        print("Loading T5-Small Model for Translation...")
        self.translator = pipeline("translation_en_to_de", model="t5-small")
        print("Model loaded successfully!")

    def detect_language(self, text):
        """
        Detects the language of the input text using 'langdetect' library.
        Returns the ISO language code (e.g., 'en', 'tr', 'de').
        """
        try:
            # Short text workaround: explicit handling for common short words
            text_lower = text.lower().strip()
            if text_lower in ["hello", "hi", "how are you", "good morning"]:
                return "en"
            if text_lower in ["merhaba", "selam", "naber", "gunaydin", "günaydın"]:
                return "tr"
            
            return detect(text)
        except Exception:
            return "unknown"

    def process_text(self, text):
        """
        1. Detects language
        2. If English, translates to German (as a demo capability)
        3. Returns both detection info and translation.
        """
        if not text or not text.strip():
            return {"error": "Input text cannot be empty."}

        detected_lang = self.detect_language(text)
        
        result = {
            "original_text": text,
            "detected_language": detected_lang,
            "translation": None
        }

        # Demo Logic: If text is English, translate to German.
        if detected_lang == 'en':
            # T5 pipeline returns list of dicts: [{'translation_text': '...'}]
            trans_output = self.translator(text)
            result["translation"] = trans_output[0]['translation_text']
            result["target_language"] = "de"
        else:
            result["note"] = "Translation currently supports only English -> German for this demo."

        return result

if __name__ == "__main__":
    # --- Manual Testing Tool ---
    assistant = LanguageAssistant()
    
    print("\n" + "="*40)
    print("      AI LANGUAGE ASSISTANT")
    print("      (Detects Language & Translates EN->DE)")
    print("="*40)
    
    while True:
        try:
            text = input("\nEnter text (or 'exit'): ")
            if text.lower() in ['exit', 'quit']:
                break
            
            if not text.strip():
                continue

            res = assistant.process_text(text)
            
            if "error" in res:
                print(f"Error: {res['error']}")
                continue

            print("\n--- RESULT ---")
            print(f"Detected Language: {res['detected_language']}")
            if res.get('translation'):
                print(f"German Translation: {res['translation']}")
            else:
                print(f"Note: {res.get('note')}")
            print("-" * 40)
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

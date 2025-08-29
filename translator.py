from deep_translator import GoogleTranslator
import sys

def translate_text(text, target_lang='en', source_lang='auto'):
    """
    Translate text from source language to target language
    
    Args:
        text (str): Text to translate
        target_lang (str): Target language code (default: 'en')
        source_lang (str): Source language code (default: 'auto' for auto-detection)
    
    Returns:
        str: Translated text
    """
    try:
        # For automatic source language, we'll use 'en' as default
        if source_lang == 'auto':
            source_lang = 'en'
            
        translator = GoogleTranslator(source=source_lang, target=target_lang)
        translated = translator.translate(text)
        return translated, source_lang
    except Exception as e:
        return f"Translation error: {str(e)}", None

def display_language_codes():
    """Display common language codes"""
    print("\nCommon language codes:")
    codes = {
        'en': 'English',
        'es': 'Spanish',
        'fr': 'French',
        'de': 'German',
        'it': 'Italian',
        'ja': 'Japanese',
        'ko': 'Korean',
        'zh-cn': 'Chinese (Simplified)',
        'ru': 'Russian',
        'hi': 'Hindi'
    }
    for code, lang in codes.items():
        print(f"{code}: {lang}")

def main():
    print("Welcome to the Language Translator!")
    print("----------------------------------")
    
    while True:
        print("\nOptions:")
        print("1. Translate text")
        print("2. View language codes")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == '1':
            text = input("\nEnter text to translate: ")
            if not text:
                print("Error: Please enter some text to translate.")
                continue
                
            print("\nTip: Press Enter to auto-detect source language")
            source = input("Enter source language code (or press Enter for auto-detection): ").lower()
            if not source:
                source = 'auto'
                
            target = input("Enter target language code: ").lower()
            if not target:
                print("Error: Target language is required.")
                continue
            
            translated_text, detected_source = translate_text(text, target, source)
            print("\nResults:")
            print(f"Original text: {text}")
            if detected_source and source == 'auto':
                print(f"Detected source language: {detected_source}")
            print(f"Translated text: {translated_text}")
            
        elif choice == '2':
            display_language_codes()
            
        elif choice == '3':
            print("\nThank you for using the Language Translator!")
            sys.exit(0)
            
        else:
            print("\nInvalid choice. Please try again.")

if __name__ == "__main__":
    main()

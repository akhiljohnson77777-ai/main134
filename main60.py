import speech_recognition as sr
import pyttsx3
from googletrans import Translator
import random

engine = pyttsx3.init()
engine.setProperty("rate", 150)

def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Speak now...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text.lower()

    except sr.UnknownValueError:
        print("❌ Sorry, I couldn't understand.")
        return ""

    except sr.RequestError:
        print("❌ Speech service unavailable.")
        return ""

translator = Translator()

def translate_text(text, target_language):
    translation = translator.translate(text, dest=target_language)
    return translation.text

def choose_language():
    print("\nAvailable Languages")
    print("1. Hindi")
    print("2. Tamil")
    print("3. Telugu")
    print("4. Bengali")
    print("5. Marathi")
    print("6. Gujarati")
    print("7. Malayalam")
    print("8. Punjabi")

    languages = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa"
    }

    choice = input("Choose language (1-8): ")
    return languages.get(choice, "hi")

greetings = [
    "Hello! Nice to meet you.",
    "Hi there! How are you?",
    "Greetings, my friend!",
    "Hello! Hope you're having a great day."
]

jokes = [
    "Why don't scientists trust atoms? Because they make up everything.",
    "Why did the computer catch a cold? It left its Windows open.",
    "Why was the math book sad? Because it had too many problems.",
    "Why did the programmer quit his job? Because he didn't get arrays."
]

unknown = [
    "Sorry, I don't understand that command.",
    "Please try another command.",
    "I'm still learning that command.",
    "Can you say that differently?"
]

def main():

    speak("Welcome to Voice Master Plus!")

    while True:

        print("\nCommands:")
        print("- hello")
        print("- joke")
        print("- translate")
        print("- help")
        print("- exit")

        command = speech_to_text()

        if command == "":
            continue

        elif "hello" in command:
            speak(random.choice(greetings))

        elif "joke" in command:
            speak(random.choice(jokes))

        elif "help" in command:
            speak("You can say hello, joke, translate, or exit.")

        elif "translate" in command:

            language = choose_language()

            speak("Please speak the sentence to translate.")

            text = speech_to_text()

            if text:
                translated = translate_text(text, language)
                print("Translated:", translated)
                speak(translated)

        elif "exit" in command or "quit" in command or "stop" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak(random.choice(unknown))

if __name__ == "__main__":
    main()
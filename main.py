import speech_recognition as sr
from agent import handle_command

WAKE_WORDS = ["hey nova", "nova"]
EXIT_COMMANDS = ["exit", "stop nova", "shutdown"]

recognizer = sr.Recognizer()
mic = sr.Microphone()


with mic as source:
    recognizer.adjust_for_ambient_noise(source, duration=0.5)

def listen(timeout=5):
    with mic as source:
        audio = recognizer.listen(source, timeout=timeout)

    try:
        text = recognizer.recognize_google(audio)
        print(f"🗣️ Heard: {text}")
        return text.lower()
    except:
        return ""

def wake_word_listener():
    print("😴 Nova sleeping... say 'Hey Nova'")
    while True:
        text = listen()

        
        for exit_word in EXIT_COMMANDS:
            if exit_word in text:
                return "EXIT"

        for wake_word in WAKE_WORDS:
            if wake_word in text:
                print("✨ Nova activated")
                return "WAKE"

def command_listener():
    print("🎤 Listening for command...")
    text = listen(timeout=4)

    if not text:
        print("😴 No command heard.")
        return "SLEEP"

    for exit_word in EXIT_COMMANDS:
        if exit_word in text:
            return "EXIT"

    handle_command(text)
    return "SLEEP"


if __name__ == "__main__":
    running = True

    while running:
        state = wake_word_listener()

        if state == "EXIT":
            print("👋 Nova shutting down. Goodbye!")
            break

        state = command_listener()

        if state == "EXIT":
            print("👋 Nova shutting down. Goodbye!")
            break

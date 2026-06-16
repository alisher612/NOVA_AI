from voice.listener import listen
from voice.speaker import speak
from brain.command_processor import process_command
import time
import random
from system_control import system_control

responses = [
    "Yes, how can I help?",
    "I'm listening.",
    "What can I do for you?",
    "Ready for your command.",
    "How may I assist you?"
]

def main():

    speak("Initializing Nova")

    while True:

        command = listen()

        if command == "":
            continue

        if "nova" in command:
            print("Wake word detected")

            speak(random.choice(responses))

            time.sleep(1)

            command = listen()

            if command != "":
                process_command(command, speak)

if __name__ == "__main__":
    main()
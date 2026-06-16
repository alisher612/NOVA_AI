# from gtts import gTTS
# import pygame
# import os
# import time

# pygame.mixer.init()

# def speak(text):
#     print("Jarvis:", text)

#     filename = "voice.mp3"

#     # Generate speech
#     tts = gTTS(text=text, lang="en")
#     tts.save(filename)

#     # Play audio
#     pygame.mixer.music.load(filename)
#     pygame.mixer.music.play()

#     while pygame.mixer.music.get_busy():
#         time.sleep(0.1)

#     # Properly stop and unload file
#     pygame.mixer.music.stop()
#     pygame.mixer.music.unload()

#     time.sleep(0.2)

#     if os.path.exists(filename):
#         os.remove(filename)


from gtts import gTTS
import pygame
import os
import time

pygame.mixer.init()

def speak(text):
    print("Nova:", text)

    filename = "voice.mp3"

    # Generate speech
    tts = gTTS(text=text, lang="en")
    tts.save(filename)

    # Play audio
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.music.stop()
    pygame.mixer.music.unload()

    time.sleep(0.2)

    if os.path.exists(filename):
        os.remove(filename)
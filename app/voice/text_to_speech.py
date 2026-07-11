from gtts import gTTS
import os
import pygame


class TextToSpeech:

    def speak(self, text):

        filename = "voice.mp3"

        tts = gTTS(text=text, lang="en")

        tts.save(filename)

        pygame.init()
        pygame.mixer.init()

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            continue

        pygame.quit()

        os.remove(filename)
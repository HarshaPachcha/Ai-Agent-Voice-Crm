from app.voice.speech_to_text import SpeechToText
from app.voice.text_to_speech import TextToSpeech


class VoiceCaller:

    def __init__(self):

        self.tts = TextToSpeech()
        self.stt = SpeechToText()

    def start(self):

        print("\nVoice Call Started\n")

        self.tts.speak(
            "Hello. This is Alex from GrowEasy AI. Is this a good time to talk?"
        )

        reply = self.stt.listen()

        return reply
import speech_recognition as sr


class SpeechToText:

    def listen(self):

        recognizer = sr.Recognizer()

        with sr.Microphone() as source:

            print("🎤 Speak now (5 seconds)...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            try:
                audio = recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            except sr.WaitTimeoutError:
                print("No speech detected.")
                return ""

        try:

            text = recognizer.recognize_google(audio)

            print("Customer:", text)

            return text

        except sr.UnknownValueError:
            print("Could not understand audio.")
            return ""

        except sr.RequestError as e:
            print("Speech Recognition Error:", e)
            return ""
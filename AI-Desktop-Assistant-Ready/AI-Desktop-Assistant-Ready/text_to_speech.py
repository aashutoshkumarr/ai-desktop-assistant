import pyttsx3


def text_to_speech(text: str) -> None:
    engine = pyttsx3.init()
    engine.setProperty("rate", max(100, engine.getProperty("rate") - 70))
    engine.say(text)
    engine.runAndWait()

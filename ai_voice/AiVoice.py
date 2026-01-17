from gtts import gTTS
import os

def text_to_speech(text, language='en'):
    """
    Convert text to speech using Google Text-to-Speech.

    Args:
        text (str): The text to be converted to speech.
        language (str): The language of the text (default: English).

    Returns:
        None
    """
    audio = gTTS(text=text, lang=language, slow=False)
    audio.save("text_to_speech.mp3")
    os.system("start text_to_speech.mp3")  # for Windows
    # os.system("afplay text_to_speech.mp3")  # for macOS
    # os.system("mpg321 text_to_speech.mp3")  # for Linux

# Example usage:
text = "Hello, this is a text-to-speech example."
text_to_speech(text)



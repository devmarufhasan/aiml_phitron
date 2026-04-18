from google import genai
import os
from dotenv import load_dotenv
import io

load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

if not my_api_key:
    raise ValueError("GEMINI_API_KEY is missing. Add it to your .env file.")

client = genai.Client(api_key=my_api_key)


def note_generator(images):
    prompt = "Summarize the content of the above images in a concise manner, highlighting the key points and main ideas. The summary should be clear and easy to understand, providing an overview of the information presented in the images."
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt],
    )
    return response.text


def text_to_speech(text):
    try:
        from gtts import gTTS
    except ModuleNotFoundError as exc:
        raise ModuleNotFoundError(
            "gTTS is not installed. Add it to your environment to enable audio summaries."
        ) from exc

    tts = gTTS(text=text, lang="en")
    audio_data = io.BytesIO()
    tts.write_to_fp(audio_data)
    audio_data.seek(0)
    return audio_data


def quiz_generator(images, difficulty):
    prompt = f"Generate 5 quiz questions based on the content of the above images. The questions should be of {difficulty} difficulty level and should cover the key points and main ideas from the images."
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt],
    )
    return response.text

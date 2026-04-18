from google import genai
import os, io
from dotenv import load_dotenv
from gtts import gTTS

load_dotenv()

my_api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=my_api_key)

def note_generator(images):
    prompt = """Summarize the picture in note formate in language Bangla at max 100 words 
    make sure to add necessary markdown to differentiate different section"""

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images,prompt],
    )

    return response.text

def audio_transcription(text):
    speech = gTTS(text,lang='bn',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(image,difficulty):
    prompt = f"Generate 3 quizzes based on the {difficulty} level.Make sure to add necessary markdown to differentiate different section.At last after the quiz question add the right answer of those quizzes"

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image,prompt],
    )

    return response.text
    

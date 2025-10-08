import os
from google.cloud import texttospeech
import uuid
import asyncio

# Set your Google credentials (replace with your path)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"D:\For my learning\THIRAN-25\my-key.json"

client = texttospeech.TextToSpeechClient()
OUTPUT_DIR = "data/transcripts"

async def convert_text_to_audio(text: str) -> str:
    """
    Convert text to speech using Google Cloud TTS.
    Returns the path to the saved audio file.
    """
    if not text:
        return ""
    
    synthesis_input = texttospeech.SynthesisInput(text=text)
    
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-IN",
        name="en-IN-Wavenet-C",
        ssml_gender=texttospeech.SsmlVoiceGender.FEMALE
    )
    
    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3,
        speaking_rate=0.9
    )
    
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(
        None, lambda: client.synthesize_speech(
            input=synthesis_input, voice=voice, audio_config=audio_config
        )
    )
    
    # Save the audio file
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filename = f"{uuid.uuid4()}.mp3"
    file_path = os.path.join(OUTPUT_DIR, filename)
    
    with open(file_path, "wb") as out:
        out.write(response.audio_content)
    
    return file_path

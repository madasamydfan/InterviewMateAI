import io
import os
from google.cloud import speech

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"D:\For my learning\THIRAN-25\my-key.json"

client = speech.SpeechClient()

async def convert_audio_to_text(audio_bytes: bytes):
    try:
        print("🎧 Received audio bytes:", len(audio_bytes))
        audio = speech.RecognitionAudio(content=audio_bytes)
        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            sample_rate_hertz=16000,
            language_code="en-US"
        )
        response = client.recognize(config=config, audio=audio)
        if not response.results:
            print("⚠️ No speech detected — maybe silence or bad mic input.")
            return "NO_AUDIO"
        text = response.results[0].alternatives[0].transcript
        print("✅ STT Output:", text)
        return text
    except Exception as e:
        print("❌ STT Error:", e)
        return "ERROR"

from google.cloud import texttospeech
import simpleaudio as sa
import os

# Set Google credentials
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"D:\For my learning\THIRAN-25\my-key.json"

# Initialize client
client = texttospeech.TextToSpeechClient()

# Text to speak
text = "Hello, welcome to your AI interview session Maadasamy."

# Synthesis input
synthesis_input = texttospeech.SynthesisInput(text=text)

# Voice configuration (Indian accent, slower, female)
voice = texttospeech.VoiceSelectionParams(
    language_code="en-IN",
    name="en-IN-Wavenet-C",
    ssml_gender=texttospeech.SsmlVoiceGender.FEMALE
)

# Audio configuration (LINEAR16 for simpleaudio)
audio_config = texttospeech.AudioConfig(
    audio_encoding=texttospeech.AudioEncoding.LINEAR16,
    speaking_rate=0.9
)

# Perform TTS request
response = client.synthesize_speech(
    input=synthesis_input, voice=voice, audio_config=audio_config
)

# Play audio immediately
wave_obj = sa.WaveObject(response.audio_content, num_channels=1, bytes_per_sample=2, sample_rate=24000)
play_obj = wave_obj.play()
play_obj.wait_done()

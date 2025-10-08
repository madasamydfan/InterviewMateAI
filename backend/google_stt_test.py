import os
import pyaudio
from google.cloud import speech

# If you don’t want to set env var outside, do this:
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"D:\For my learning\THIRAN-25\my-key.json"

# Google client
client = speech.SpeechClient()

# Audio recording params
RATE = 16000
CHUNK = int(RATE / 10)  # 100ms

# Microphone streaming generator
def mic_stream():
    p = pyaudio.PyAudio()
    stream = p.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=RATE,
        input=True,
        frames_per_buffer=CHUNK,
    )
    print("🎤 Speak now...")
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        yield speech.StreamingRecognizeRequest(audio_content=data)

# Config for recognizer
config = speech.RecognitionConfig(
    encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
    sample_rate_hertz=RATE,
    language_code="en-US",
)
streaming_config = speech.StreamingRecognitionConfig(
    config=config,
    interim_results=True  # show partial results while speaking
)

# Start streaming
requests = mic_stream()
responses = client.streaming_recognize(streaming_config, requests)

# Process responses
for response in responses:
    for result in response.results:
        print("Transcript:", result.alternatives[0].transcript)

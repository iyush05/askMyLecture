import os
import subprocess
import requests
import tempfile
from huggingface_hub import InferenceClient

HF_API_URL = "https://router.huggingface.co/fal-ai/fal-ai/whisper"
headers = {
    "Authorization": f"Bearer {os.environ['HF_TOKEN']}",
}
client = InferenceClient(
    provider="hf-inference",
    api_key=os.environ["HF_TOKEN"],
)

def extract_audio(video_bytes: bytes) -> str:
    """Converting the video file to audio"""
    temp_video = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    temp_audio = tempfile.NamedTemporaryFile(suffix=".flac", delete=False)

    with open(temp_video.name, "wb") as f:
        f.write(video_bytes)
    
    subprocess.run([
        "ffmpeg", "-y", "-i", temp_video.name,
        "-ar", "16000", "-ac", "1",
        temp_audio.name
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    return temp_audio.name

def transcribe_audio(audio_path: str):
    """Sends audio to HF using WhisperX to get the transcription"""
    with open(audio_path, "rb") as f:
        audio_bytes = f.read()

    files = {"file": (os.path.basename(audio_path), audio_bytes, "audio/flac")}

    output = client.automatic_speech_recognition(
        model="openai/whisper-large-v3-turbo",
        audio=audio_path,
    )

    print(output)
    
    return output.get("text", str(output))

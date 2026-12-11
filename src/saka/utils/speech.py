import os, subprocess, piper, wave, sys
from pathlib import Path

data_dir = "voices"

voice_name = "en_US-hfc_female-medium"

voice: piper.PiperVoice | None = None


def generate_speech(text: str):
    if voice is None:
        print("Voice is none")
        return

    with wave.open("audio/out.wav", "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)


def download_voice():
    os.makedirs(data_dir, exist_ok=True)

    onnx_path = os.path.join(data_dir, f"{voice_name}.onnx")
    json_path = os.path.join(data_dir, f"{voice_name}.onnx.json")

    if not (os.path.exists(onnx_path) and os.path.exists(json_path)):
        subprocess.run(
            [
                sys.executable,
                "-m",
                "piper.download_voices",
                voice_name,
                "--data-dir",
                data_dir,
            ],
            check=True,
        )
        print(f"Downloded {voice_name}")
    else:
        print("Voice already exists, skipping download")


def setup_voice():
    global voice
    download_voice()
    voice = piper.PiperVoice.load(f"{data_dir}/{voice_name}.onnx")

import openwakeword
import sounddevice as sd
import numpy as np
from typing import cast, Callable
from saka.utils.playback import stop_playback

model = openwakeword.Model(
    wakeword_models=["wakeword/hey_strontium.onnx"], inference_framework="onnx"
)

SAMPLE_RATE = 16000
CHUNK_SIZE = 1280
THRESHOLD = 0.5

wakeword_detected = False


def audio_callback(indata: np.ndarray, frames: int, time, status: sd.CallbackFlags):
    global wakeword_detected

    chunk = indata[:, 0].copy()

    prediction = cast(dict[str, float], model.predict(chunk))

    score = prediction["hey_strontium"]

    if score >= THRESHOLD:
        print("Wake word detected")
        wakeword_detected = True
        stop_playback()


def listen_for_wakeword(on_wakeword: Callable[[], None]):
    global wakeword_detected

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        blocksize=CHUNK_SIZE,
        dtype="int16",
        callback=audio_callback,
    ):
        print("Listening for wakeword")

        while True:
            if wakeword_detected:
                on_wakeword()
                wakeword_detected = False

            sd.sleep(100)

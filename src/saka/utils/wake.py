import openwakeword, openwakeword.utils
import sounddevice as sd
import numpy as np
from typing import cast, Callable
from saka.utils.playback import stop_playback

openwakeword.utils.download_models()

model = openwakeword.Model(
    wakeword_models=["wakeword/hey_strontium.onnx"], inference_framework="onnx"
)

SAMPLE_RATE = 16000
CHUNK_SIZE = 1280
THRESHOLD = 0.5

wakeword_detected = False
busy = False


def audio_callback(indata: np.ndarray, frames: int, time, status: sd.CallbackFlags):
    global wakeword_detected

    if wakeword_detected or busy:
        return

    chunk = indata[:, 0].copy()

    prediction = cast(dict[str, float], model.predict(chunk))

    score = prediction["hey_strontium"]

    if score >= THRESHOLD:
        print("Wake word detected")
        wakeword_detected = True
        stop_playback()


def set_busy(value: bool):
    global busy
    if not value:
        model.reset()
    busy = value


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
                wakeword_detected = False
                set_busy(True)
                try:
                    on_wakeword()
                finally:
                    set_busy(False)

            sd.sleep(100)

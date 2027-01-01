import argparse, threading, hassil, openwakeword.utils
from dotenv import load_dotenv
from pathlib import Path
from saka.utils.intents import parse_intent, open_intents
from saka.utils.response import generate_response
from saka.utils.speech import setup_voice, generate_speech
from saka.utils.rvc import convert_audio, apply_rvc_config
from saka.utils.playback import playback_audio
from saka.utils.speech_to_text import listen_to_audio, transcribe
from saka.utils.wake import listen_for_wakeword, set_busy
from saka.server.server import (
    start_websocket_server,
    broadcast_message,
    broadcast_listening,
    broadcast_prompt,
)
from saka.integrations.home_assistant import get_areas, get_devices

parser = argparse.ArgumentParser()
parser.add_argument("--rvc", type=str, default=None, help="Path to RVC model")
parser.add_argument("--index", type=str, default=None, help="Path to RVC index")

args = parser.parse_args()
rvc_model: str | None = args.rvc
rvc_index: str | None = args.index

intents: hassil.Intents | None = None
areas: list[str] = []
devices: list[str] = []


def on_wakeword():
    print("Inside on_wakeword")

    if intents is None:
        return

    broadcast_listening()

    listen_to_audio()
    sentence = transcribe()
    print(sentence)

    broadcast_prompt(sentence)

    intent = parse_intent(sentence, intents, areas, devices)
    response = generate_response(intent)
    print(response)

    broadcast_message(response)

    generate_speech(response)

    if rvc_model is not None:
        convert_audio(rvc_model)

    set_busy(False)

    playback_audio("audio/out_edited.wav" if rvc_model is not None else "audio/out.wav")

    print("Reached the end of on_wakeword")


def main():
    global intents, areas, devices

    load_dotenv()

    ws_thread = threading.Thread(target=start_websocket_server, daemon=True)
    ws_thread.start()

    Path("audio").mkdir(parents=True, exist_ok=True)

    intents = open_intents()

    setup_voice()
    openwakeword.utils.download_models()
    if rvc_model is not None:
        apply_rvc_config(rvc_model, rvc_model, "" if rvc_index is None else rvc_index)

    areas = get_areas()
    devices = get_devices()

    listen_for_wakeword(lambda: on_wakeword())


if __name__ == "__main__":
    main()

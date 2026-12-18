import yaml, hassil, argparse, threading
from dotenv import load_dotenv
from pathlib import Path
from saka.utils.intents import parse_intent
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

parser = argparse.ArgumentParser()
parser.add_argument("--rvc", type=bool, default=False, help="Use RVC")
args = parser.parse_args()
use_rvc: bool = args.rvc


def on_wakeword(intents):
    print("Inside on_wakeword")

    broadcast_listening()

    listen_to_audio()
    sentence = transcribe()
    print(sentence)

    broadcast_prompt(sentence)

    intent = parse_intent(sentence, intents)
    response = generate_response(intent)
    print(response)

    broadcast_message(response)

    generate_speech(response)

    if use_rvc:
        convert_audio("miku")

    set_busy(False)

    playback_audio("audio/out_edited.wav" if use_rvc else "audio/out.wav")

    print("Reached the end of on_wakeword")


def main():
    load_dotenv()

    ws_thread = threading.Thread(target=start_websocket_server, daemon=True)
    ws_thread.start()

    Path("audio").mkdir(parents=True, exist_ok=True)

    with open("intents.yaml", "r", encoding="utf-8") as f:
        intents_dict = yaml.safe_load(f)

    intents = hassil.Intents.from_dict(intents_dict)

    setup_voice()
    if use_rvc:
        apply_rvc_config("miku", "models/miku.pth", "models/miku.index")

    listen_for_wakeword(lambda: on_wakeword(intents))


if __name__ == "__main__":
    main()

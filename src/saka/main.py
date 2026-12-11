import yaml, hassil
from .utils.intents import parse_intent
from .utils.response import generate_response
from .utils.speech import setup_voice, generate_speech
from .utils.rvc import convert_audio


def main():
    with open("intents.yaml", "r", encoding="utf-8") as f:
        intents_dict = yaml.safe_load(f)

    intents = hassil.Intents.from_dict(intents_dict)

    setup_voice()

    tests = [
        "what the current time",
        # 'time rn',
        # 'what is the time now'
    ]

    for sentence in tests:
        intent = parse_intent(sentence, intents)
        response = generate_response(intent)
        print(response)
        generate_speech(response)
        # sample
        convert_audio("miku", "models/miku.pth", "models/miku.index")


if __name__ == "__main__":
    main()

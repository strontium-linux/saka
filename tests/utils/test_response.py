from saka.utils.intents import parse_intent, open_intents
from saka.utils.response import generate_response


def test_generate_response():
    intents = open_intents()
    intent = parse_intent(input("> "), intents, [], [])
    response = generate_response(intent)
    print(response)

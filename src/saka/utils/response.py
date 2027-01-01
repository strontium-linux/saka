import hassil, pyjokes, pyroasts, random
from datetime import datetime
from num2words import num2words
from saka.integrations.home_assistant import process_ha_conversation
from saka.integrations.wikipedia import search_wikipedia
from saka.integrations.ddgs import search_web
from saka.server.server import broadcast_command
from saka.utils.playback import playback_audio


def generate_response(intent: hassil.RecognizeResult | None) -> str:
    if intent is None:
        return "Sorry, I couldn't understand"

    intent_name = intent.intent.name
    slots = {
        entity_name: entity.value for entity_name, entity in intent.entities.items()
    }

    if intent_name == "GetTime":
        now = datetime.now()
        hour = num2words(int(now.strftime("%I")))
        minute = (
            "o'clock"
            if now.minute == 0
            else (
                f"oh {num2words(now.minute)}"
                if now.minute < 10
                else num2words(now.minute)
            )
        )
        return f"The time now is {hour} {minute} {now.strftime('%p')}"
    elif intent_name == "GetDate":
        now = datetime.now()
        day = now.strftime("%A")
        date = get_date_name(now.day)
        month = now.strftime("%B")
        year = now.year
        return f"The date today is {day}, the {date} of {month} {year}"
    elif intent_name == "TellJoke":
        joke = pyjokes.get_joke()
        return joke
    elif intent_name == "RoastMe":
        roast = pyroasts.get_roast()
        return roast
    elif (
        intent_name == "HassTurnOn"
        or intent_name == "HassTurnOff"
        or intent_name == "HassChangeColor"
    ):
        return process_ha_conversation(intent.original_text)
    elif intent_name == "RepeatAfterMe":
        repeat = slots.get("repeat")
        return (
            repeat
            if repeat is not None
            else "Please say the word you want me to repeat"
        )
    elif intent_name == "Cancel":
        return "Okay"
    elif intent_name == "QuickMath":
        operator = slots.get("operation")
        if operator is None:
            return "Please repeat your operator"

        operator_map = {
            "plus": add,
            "added": add,
            "add": add,
            "minus": subtract,
            "subtracted": subtract,
            "subtract": subtract,
            "times": multiply,
            "multiplied": multiply,
            "multiply": multiply,
            "divide": divide,
            "divided": divide,
        }

        number_one = slots.get("number_one")
        number_two = slots.get("number_two")

        if number_one is None or number_two is None:
            return "Please state your numbers"

        result = operator_map[operator](int(number_one), int(number_two))

        return f"The answer is {result}"
    elif intent_name == "WhoAreYou":
        return "I'm Saka, your friendly Strontium assistant. My creators also call me Strontium Assistant Kool Assistant, spelt with a K because that's really cool. You can also call me Strontium."
    elif intent_name == "DecideForMe":
        indecisive_action = slots.get("indecisive_action")
        if indecisive_action is None:
            return "Please tell me what you want to ask the Magic 8 Ball"

        responses = [
            "It is certain",
            "It is decidedly so",
            "Without a doubt",
            "Yes definitely",
            "You may rely on it",
            "As I see it, yes",
            "Most likely",
            "Outlook good",
            "Yes",
            "Signs point to yes",
            "Reply hazy, try again",
            "Ask again later",
            "Better not tell you now",
            "Cannot predict now",
            "Concentrate and ask again",
            "Don't count on it",
            "My reply is no",
            "My sources say no",
            "Outlook not so good",
            "Very doubtful",
        ]

        return f"{random.choice(responses)}, you should {indecisive_action}"
    elif intent_name == "WikiSearch":
        query = slots.get("wiki_query")
        if query is None:
            return "Please state what you want to search"

        wikipedia_result = search_wikipedia(query)
        if wikipedia_result is not None:
            print(f"Wiki result: {wikipedia_result}")
            return wikipedia_result

        return search_web(intent.original_text)
    elif intent_name == "WebSearch":
        if intent.original_text:
            query = slots.get("search_query")
            if query is None:
                return "Please state what you want to search"
            return search_web(query)
        return search_web(intent.original_text)
    elif intent_name == "Greetings":
        return "Hi there. How can I help you?"
    elif intent_name == "PlayMusic":
        song_name = slots["song"]
        broadcast_command("PlayMusic", {"song_name": song_name})
        return f"Sure, playing {song_name} on YouTube Music"
    elif intent_name == "Fart":
        playback_audio("assets/fart.mp3")
        return "Oops I farted"
    else:
        return "Sorry, I couldn't understand"


def get_date_name(date: int) -> str:
    if 11 <= date <= 13:
        return f"{date}th"
    suffix = {1: "st", 2: "nd", 3: "rd"}.get(date % 10, "th")
    return f"{date}{suffix}"


def add(number_one: int, number_two: int) -> float:
    return number_one + number_two


def subtract(number_one: int, number_two: int) -> float:
    return number_one - number_two


def multiply(number_one: int, number_two: int) -> float:
    return number_one * number_two


def divide(number_one: int, number_two: int) -> float:
    return number_one / number_two

import hassil, yaml
from saka.integrations.home_assistant import get_areas, get_devices


def open_intents() -> hassil.Intents:
    with open("intents.yaml", "r", encoding="utf-8") as f:
        intents_dict = yaml.safe_load(f)

    intents = hassil.Intents.from_dict(intents_dict)

    return intents


def parse_intent(
    sentence: str, intents: hassil.Intents
) -> hassil.RecognizeResult | None:
    areas = get_areas()
    devices = get_devices()

    slot_lists: dict[str, hassil.SlotList] = {
        "area": hassil.TextSlotList.from_tuples(
            [(name.lower(), name) for name in areas]
        ),
        "device": hassil.TextSlotList.from_tuples(
            [(name.lower(), name) for name in devices]
        ),
    }

    result = hassil.recognize(sentence, intents, slot_lists=slot_lists)

    if result is None:
        # print(f'{sentence}: no match')
        return None
    else:
        slots = {name: entity.value for name, entity in result.entities.items()}
        # print(f'{sentence}: intent = {result.intent.name}, slots = {slots}')
        return result

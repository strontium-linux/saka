import hassil

def parse_intent(sentence: str, intents: hassil.Intents) -> hassil.RecognizeResult | None:
	result = hassil.recognize(sentence, intents)
	if result is None:
		# print(f'{sentence}: no match')
		return None
	else:
		slots = {name: entity.value for name, entity in result.entities.items()}
		# print(f'{sentence}: intent = {result.intent.name}, slots = {slots}')
		return result
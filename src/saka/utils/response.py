import hassil
from datetime import datetime

def generate_response(intent: hassil.RecognizeResult | None) -> str:
	if intent is None:
		return 'Sorry, I couldn\'t understand'

	intent_name = intent.intent.name

	if intent_name == 'GetTime':
		time = datetime.now()
		return f'The time now is {time.hour} {time.minute}'
	else:
		return 'Sorry, I couldn\'t understand'

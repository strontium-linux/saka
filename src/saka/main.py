import yaml, hassil
from .utils.intents import parse_intent
from .utils.response import generate_response
from .utils.speech import setup_voice, generate_speech

def main():
	with open('intents.yaml', 'r', encoding='utf-8') as f:
		intents_dict = yaml.safe_load(f)

	intents = hassil.Intents.from_dict(intents_dict)

	setup_voice()

	tests = [
		'what the current time',
		# 'time rn',
		# 'what is the time now'
	]

	for sentence in tests:
		intent = parse_intent(sentence, intents)
		response = generate_response(intent)
		print(response)
		generate_speech(response)

if __name__ == '__main__':
	main()
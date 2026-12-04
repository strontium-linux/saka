import yaml, hassil

def main():
	with open('intents.yaml', 'r', encoding='utf-8') as f:
		intents_dict = yaml.safe_load(f)

	intents = hassil.Intents.from_dict(intents_dict)

	tests = [
		'what the current time',
		'time rn',
		'what is the time now'
	]

	for sentence in tests:
		result = hassil.recognize(sentence, intents)
		print(result)

if __name__ == '__main__':
	main()
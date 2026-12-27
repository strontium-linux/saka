from saka.utils.speech import setup_voice, generate_speech


def test_generate_speech():
    setup_voice()
    generate_speech(input("> "))

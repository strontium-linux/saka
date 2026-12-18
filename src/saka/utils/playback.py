import soundfile as sf
import sounddevice as sd


def playback_audio(audio_file: str):
    data, sample_rate = sf.read(audio_file)
    sd.play(data, sample_rate)
    sd.wait()


def stop_playback():
    sd.stop()

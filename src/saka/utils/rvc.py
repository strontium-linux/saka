from infer_rvc_python import BaseLoader
import time

converter = BaseLoader(only_cpu=False, hubert_path=None, rmvpe_path=None)


def apply_rvc_config(tag: str, file_model: str, file_index: str = ""):
    converter.apply_conf(
        tag=tag,
        file_model=file_model,
        pitch_algo="rmvpe+",
        pitch_lvl=0,
        file_index=file_index,
        index_influence=1.0,
        respiration_median_filtering=3,
        envelope_ratio=0.25,
        consonant_breath_protection=0.33,
    )


def convert_audio(tag: str):
    start = time.perf_counter()
    result = converter("audio/out.wav", tag, False)
    end = time.perf_counter()
    print(f"Time to convert: {end - start:.4f}s")
    print(result)

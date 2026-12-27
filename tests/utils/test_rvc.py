from saka.utils.rvc import apply_rvc_config, convert_audio


def test_convert_audio():
    apply_rvc_config("miku", "models/miku.pth", "models/miku.index")
    convert_audio("miku")

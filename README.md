# Saka - Strontium Assistant Kool Assistant

Saka, which stands for Strontium Assistant Kool Assistant, is a voice assistant that uses Natural Language Understanding using the HassIL library.

## Building

### Prerequisites

- **Python 3.10**

You can run `setup.sh` for quick setup.

If not, here is how you can set Saka up.

1. **Intialize the virtual environment**
```bash
python3.10 -m venv .venv
```

2, **Change environment source**
```bash
source .venv/bin/activate
```

3. **Install the dependencies**
```bash
pip install -e .
```

4. **Run the program**
```bash
saka
```

## Editing models

To pass a voice for RVC, pass `--rvc models/your_model.pth`. Any RVC `pth` model will do.

To pass an index for RVC, oass `--index models/your_index.index`.

## License

Saka, like other Strontium Linux projects, is licensed under the [Apache 2.0 License](./LICENSE)

© 2026 (ing) Studios, Strontium Linux contributors, and Ethan Lee
import json
from pathlib import Path

CAMINHO_CONFIG = Path(__file__).resolve().parent / "config.json"

with open(CAMINHO_CONFIG, encoding="utf-8") as arquivo:
    CONFIG: dict = json.load(arquivo)

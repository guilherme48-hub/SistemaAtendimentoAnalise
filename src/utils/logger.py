from datetime import datetime
from pathlib import Path


def registrar_log(mensagem):
    Path("data").mkdir(exist_ok=True)
    with open("data/logs.txt", "a", encoding="utf-8") as arquivo:
        data = datetime.now().isoformat(timespec="seconds")
        arquivo.write(f"[{data}] {mensagem}\n")

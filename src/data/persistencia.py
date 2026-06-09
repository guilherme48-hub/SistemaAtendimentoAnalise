import json
from pathlib import Path

from src.models.cliente import Cliente
from src.models.atendente import Atendente
from src.models.atendimento import Atendimento


ARQUIVO_DADOS = Path("data/dados.json")


def salvar_dados(clientes, atendentes, historico, abertos, proximo_id):
    ARQUIVO_DADOS.parent.mkdir(exist_ok=True)

    dados = {
        "clientes": [cliente.to_dict() for cliente in clientes],
        "atendentes": [atendente.to_dict() for atendente in atendentes],
        "historico": [atendimento.to_dict() for atendimento in historico],
        "abertos": [atendimento.to_dict() for atendimento in abertos],
        "proximo_atendimento_id": proximo_id,
    }

    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


def carregar_dados():
    if not ARQUIVO_DADOS.exists():
        return [], [], [], [], 1

    with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    clientes = [Cliente.from_dict(item) for item in dados.get("clientes", [])]
    atendentes = [Atendente.from_dict(item) for item in dados.get("atendentes", [])]
    historico = [Atendimento.from_dict(item) for item in dados.get("historico", [])]
    abertos = [Atendimento.from_dict(item) for item in dados.get("abertos", [])]
    proximo_id = dados.get("proximo_atendimento_id", 1)

    return clientes, atendentes, historico, abertos, proximo_id

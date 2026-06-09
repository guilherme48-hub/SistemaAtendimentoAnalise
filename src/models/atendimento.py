from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class Atendimento:
    atendimento_id: int
    cliente_id: int
    atendente_id: int | None
    data_abertura: str
    data_finalizacao: str | None = None
    duracao_minutos: int | None = None
    finalizado: bool = False

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def criar(atendimento_id, cliente_id):
        return Atendimento(
            atendimento_id=atendimento_id,
            cliente_id=cliente_id,
            atendente_id=None,
            data_abertura=datetime.now().isoformat(timespec="seconds"),
        )

    @staticmethod
    def from_dict(dados):
        return Atendimento(
            atendimento_id=dados["atendimento_id"],
            cliente_id=dados["cliente_id"],
            atendente_id=dados.get("atendente_id"),
            data_abertura=dados["data_abertura"],
            data_finalizacao=dados.get("data_finalizacao"),
            duracao_minutos=dados.get("duracao_minutos"),
            finalizado=dados.get("finalizado", False),
        )

    def __str__(self):
        status = "Finalizado" if self.finalizado else "Aberto"
        return (
            f"Atendimento {self.atendimento_id} | Cliente {self.cliente_id} | "
            f"Atendente {self.atendente_id} | {status} | Duracao: {self.duracao_minutos}"
        )

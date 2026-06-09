from dataclasses import dataclass, asdict


@dataclass
class Atendente:
    atendente_id: int
    nome: str
    ocupado: bool = False
    cliente_atual_id: int | None = None

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(dados):
        return Atendente(
            atendente_id=dados["atendente_id"],
            nome=dados["nome"],
            ocupado=dados.get("ocupado", False),
            cliente_atual_id=dados.get("cliente_atual_id"),
        )

    def __str__(self):
        status = "Ocupado" if self.ocupado else "Livre"
        return f"ID {self.atendente_id} | {self.nome} | {status}"

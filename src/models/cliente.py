from dataclasses import dataclass, asdict


@dataclass
class Cliente:
    cliente_id: int
    nome: str
    telefone: str
    prioridade: bool
    ativo: bool = True

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(dados):
        return Cliente(
            cliente_id=dados["cliente_id"],
            nome=dados["nome"],
            telefone=dados["telefone"],
            prioridade=dados["prioridade"],
            ativo=dados.get("ativo", True),
        )

    def __str__(self):
        tipo = "Prioridade" if self.prioridade else "Comum"
        status = "Ativo" if self.ativo else "Inativo"
        return f"ID {self.cliente_id} | {self.nome} | {self.telefone} | {tipo} | {status}"

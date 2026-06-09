from collections import deque


class Fila:
    """Fila comum FIFO: primeiro que entra, primeiro que sai."""

    def __init__(self):
        self._dados = deque()

    def entrar(self, item):
        self._dados.append(item)

    def sair(self):
        if self.vazia():
            return None
        return self._dados.popleft()

    def vazia(self):
        return len(self._dados) == 0

    def tamanho(self):
        return len(self._dados)

    def contem_cliente(self, cliente_id):
        return any(item.cliente_id == cliente_id for item in self._dados)

    def para_lista(self):
        return list(self._dados)

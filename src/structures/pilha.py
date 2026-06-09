class Pilha:
    """Pilha LIFO usada para desfazer a ultima finalizacao."""

    def __init__(self):
        self._dados = []

    def empilhar(self, item):
        self._dados.append(item)

    def desempilhar(self):
        if self.vazia():
            return None
        return self._dados.pop()

    def vazia(self):
        return len(self._dados) == 0

    def tamanho(self):
        return len(self._dados)

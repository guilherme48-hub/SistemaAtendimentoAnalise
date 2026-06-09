class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class ListaEncadeada:
    """Lista encadeada simples para controlar clientes ativos."""

    def __init__(self):
        self.inicio = None

    def inserir(self, valor):
        novo = No(valor)
        if self.inicio is None:
            self.inicio = novo
            return
        atual = self.inicio
        while atual.proximo is not None:
            atual = atual.proximo
        atual.proximo = novo

    def remover_por_id(self, cliente_id):
        atual = self.inicio
        anterior = None

        while atual is not None:
            if atual.valor.cliente_id == cliente_id:
                if anterior is None:
                    self.inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                return True
            anterior = atual
            atual = atual.proximo

        return False

    def para_lista(self):
        resultado = []
        atual = self.inicio
        while atual is not None:
            resultado.append(atual.valor)
            atual = atual.proximo
        return resultado

    def reconstruir(self, clientes):
        self.inicio = None
        for cliente in clientes:
            if cliente.ativo:
                self.inserir(cliente)

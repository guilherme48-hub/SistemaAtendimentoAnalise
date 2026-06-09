def busca_binaria_clientes(clientes_ordenados, cliente_id):
    """Busca binaria iterativa em vetor ordenado por id. O(log n)."""
    esquerda = 0
    direita = len(clientes_ordenados) - 1

    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        cliente = clientes_ordenados[meio]

        if cliente.cliente_id == cliente_id:
            return cliente
        if cliente.cliente_id < cliente_id:
            esquerda = meio + 1
        else:
            direita = meio - 1

    return None


def busca_recursiva_historico(historico, cliente_id, indice=0, resultado=None):
    """Busca recursiva de atendimentos por cliente."""
    if resultado is None:
        resultado = []

    if indice >= len(historico):
        return resultado

    if historico[indice].cliente_id == cliente_id:
        resultado.append(historico[indice])

    return busca_recursiva_historico(historico, cliente_id, indice + 1, resultado)

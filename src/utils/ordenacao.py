def merge_sort_por_duracao(atendimentos):
    """Merge sort para ordenar relatorios por duracao. O(n log n)."""
    if len(atendimentos) <= 1:
        return atendimentos

    meio = len(atendimentos) // 2
    esquerda = merge_sort_por_duracao(atendimentos[:meio])
    direita = merge_sort_por_duracao(atendimentos[meio:])

    return _merge(esquerda, direita)


def _merge(esquerda, direita):
    resultado = []
    i = 0
    j = 0

    while i < len(esquerda) and j < len(direita):
        duracao_esq = esquerda[i].duracao_minutos or 0
        duracao_dir = direita[j].duracao_minutos or 0

        if duracao_esq <= duracao_dir:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado


def insertion_sort_clientes_por_id(clientes):
    """Insertion sort para manter vetor ordenado por id. O(n²)."""
    ordenados = clientes[:]

    for i in range(1, len(ordenados)):
        chave = ordenados[i]
        j = i - 1

        while j >= 0 and ordenados[j].cliente_id > chave.cliente_id:
            ordenados[j + 1] = ordenados[j]
            j -= 1

        ordenados[j + 1] = chave

    return ordenados

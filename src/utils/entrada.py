def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("Entrada vazia. Digite novamente.")


def ler_int(mensagem, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"Digite um numero maior ou igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Digite um numero menor ou igual a {maximo}.")
                continue
            return valor
        except ValueError:
            print("Digite um numero inteiro valido.")


def ler_bool(mensagem):
    while True:
        valor = input(mensagem).strip().lower()
        if valor in ("s", "sim"):
            return True
        if valor in ("n", "nao", "não"):
            return False
        print("Digite s ou n.")

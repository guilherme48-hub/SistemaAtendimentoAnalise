from src.services.sistema_atendimento import SistemaAtendimento
from src.utils.entrada import ler_int, ler_texto, ler_bool


def mostrar_menu():
    print("\n" + "=" * 50)
    print(" SISTEMA DE ATENDIMENTO E ANALISE")
    print("=" * 50)
    print("1. Cadastrar cliente")
    print("2. Cadastrar atendente")
    print("3. Abrir atendimento")
    print("4. Chamar proximo atendimento")
    print("5. Finalizar atendimento")
    print("6. Ver historico por cliente")
    print("7. Desfazer ultima finalizacao")
    print("8. Remover clientes inativos")
    print("9. Relatorio de tempo medio")
    print("10. Exportar relatorio CSV")
    print("11. Buscar cliente por ID")
    print("12. Listar clientes")
    print("13. Top 5 clientes mais atendidos")
    print("14. Ver alertas de espera")
    print("0. Sair")
    print("=" * 50)


def main():
    sistema = SistemaAtendimento()
    sistema.carregar_dados()

    while True:
        mostrar_menu()
        opcao = ler_int("Escolha uma opcao: ", minimo=0, maximo=14)

        if opcao == 1:
            cliente_id = ler_int("ID do cliente: ", minimo=1)
            nome = ler_texto("Nome: ")
            telefone = ler_texto("Telefone: ")
            prioridade = ler_bool("Cliente tem prioridade? (s/n): ")
            print(sistema.cadastrar_cliente(cliente_id, nome, telefone, prioridade))

        elif opcao == 2:
            atendente_id = ler_int("ID do atendente: ", minimo=1)
            nome = ler_texto("Nome do atendente: ")
            print(sistema.cadastrar_atendente(atendente_id, nome))

        elif opcao == 3:
            cliente_id = ler_int("ID do cliente: ", minimo=1)
            print(sistema.abrir_atendimento(cliente_id))

        elif opcao == 4:
            atendente_id = ler_int("ID do atendente: ", minimo=1)
            print(sistema.chamar_proximo(atendente_id))

        elif opcao == 5:
            atendente_id = ler_int("ID do atendente: ", minimo=1)
            duracao = ler_int("Duracao em minutos: ", minimo=1)
            print(sistema.finalizar_atendimento(atendente_id, duracao))

        elif opcao == 6:
            cliente_id = ler_int("ID do cliente: ", minimo=1)
            historico = sistema.historico_por_cliente(cliente_id)
            if not historico:
                print("Nenhum atendimento encontrado para este cliente.")
            for item in historico:
                print(item)

        elif opcao == 7:
            print(sistema.desfazer_ultima_finalizacao())

        elif opcao == 8:
            print(sistema.remover_clientes_inativos())

        elif opcao == 9:
            print(sistema.relatorio_tempo_medio())

        elif opcao == 10:
            caminho = sistema.exportar_relatorio_csv()
            print(f"Relatorio exportado em: {caminho}")

        elif opcao == 11:
            cliente_id = ler_int("ID do cliente: ", minimo=1)
            cliente = sistema.buscar_cliente_por_id(cliente_id)
            print(cliente if cliente else "Cliente nao encontrado.")

        elif opcao == 12:
            sistema.listar_clientes()

        elif opcao == 13:
            top = sistema.top_5_clientes_mais_atendidos()
            if not top:
                print("Ainda nao existem atendimentos finalizados.")
            for posicao, item in enumerate(top, start=1):
                print(f"{posicao}. {item['nome']} - {item['total']} atendimento(s)")

        elif opcao == 14:
            alertas = sistema.alertas_tempo_espera()
            if not alertas:
                print("Nenhum alerta de espera alta.")
            for alerta in alertas:
                print(alerta)

        elif opcao == 0:
            sistema.salvar_dados()
            print("Dados salvos. Encerrando sistema...")
            break


if __name__ == "__main__":
    main()

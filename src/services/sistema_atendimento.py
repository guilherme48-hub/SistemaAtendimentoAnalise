import csv
from datetime import datetime
from pathlib import Path

from src.models.cliente import Cliente
from src.models.atendente import Atendente
from src.models.atendimento import Atendimento
from src.structures.fila import Fila
from src.structures.pilha import Pilha
from src.structures.lista_encadeada import ListaEncadeada
from src.data.persistencia import carregar_dados, salvar_dados
from src.utils.busca import busca_binaria_clientes, busca_recursiva_historico
from src.utils.ordenacao import insertion_sort_clientes_por_id, merge_sort_por_duracao
from src.utils.logger import registrar_log


class SistemaAtendimento:
    def __init__(self):
        self.clientes = []
        self.clientes_ordenados = []
        self.atendentes = []
        self.historico = []
        self.atendimentos_abertos = []
        self.fila_prioridade = Fila()
        self.fila_comum = Fila()
        self.pilha_desfazer = Pilha()
        self.clientes_ativos = ListaEncadeada()
        self.proximo_atendimento_id = 1

    def carregar_dados(self):
        clientes, atendentes, historico, abertos, proximo_id = carregar_dados()
        self.clientes = clientes
        self.atendentes = atendentes
        self.historico = historico
        self.atendimentos_abertos = abertos
        self.proximo_atendimento_id = proximo_id
        self._atualizar_estruturas()

    def salvar_dados(self):
        salvar_dados(
            self.clientes,
            self.atendentes,
            self.historico,
            self.atendimentos_abertos,
            self.proximo_atendimento_id,
        )

    def cadastrar_cliente(self, cliente_id, nome, telefone, prioridade):
        if self.buscar_cliente_por_id(cliente_id):
            return "Erro: ja existe cliente com este ID."

        cliente = Cliente(cliente_id, nome, telefone, prioridade)
        self.clientes.append(cliente)
        self._atualizar_estruturas()
        self.salvar_dados()
        registrar_log(f"Cliente cadastrado: {cliente_id}")
        return "Cliente cadastrado com sucesso."

    def cadastrar_atendente(self, atendente_id, nome):
        if self._buscar_atendente(atendente_id):
            return "Erro: ja existe atendente com este ID."

        atendente = Atendente(atendente_id, nome)
        self.atendentes.append(atendente)
        self.salvar_dados()
        registrar_log(f"Atendente cadastrado: {atendente_id}")
        return "Atendente cadastrado com sucesso."

    def abrir_atendimento(self, cliente_id):
        cliente = self.buscar_cliente_por_id(cliente_id)

        if cliente is None:
            return "Erro: cliente nao encontrado."
        if not cliente.ativo:
            return "Erro: cliente inativo nao pode abrir atendimento."
        if self._cliente_tem_atendimento_aberto(cliente_id):
            return "Erro: cliente ja possui atendimento aberto."

        atendimento = Atendimento.criar(self.proximo_atendimento_id, cliente_id)
        self.proximo_atendimento_id += 1

        self.atendimentos_abertos.append(atendimento)

        if cliente.prioridade:
            self.fila_prioridade.entrar(atendimento)
        else:
            self.fila_comum.entrar(atendimento)

        self.salvar_dados()
        registrar_log(f"Atendimento aberto para cliente {cliente_id}")
        return "Atendimento aberto com sucesso."

    def chamar_proximo(self, atendente_id):
        atendente = self._buscar_atendente(atendente_id)

        if atendente is None:
            return "Erro: atendente nao encontrado."
        if atendente.ocupado:
            return "Erro: atendente ja esta ocupado."

        if not self.fila_prioridade.vazia():
            atendimento = self.fila_prioridade.sair()
        elif not self.fila_comum.vazia():
            atendimento = self.fila_comum.sair()
        else:
            return "Nao ha clientes na fila."

        atendimento.atendente_id = atendente_id
        atendente.ocupado = True
        atendente.cliente_atual_id = atendimento.cliente_id

        self.salvar_dados()
        registrar_log(
            f"Atendimento {atendimento.atendimento_id} chamado pelo atendente {atendente_id}"
        )
        return f"Proximo cliente chamado: ID {atendimento.cliente_id}"

    def finalizar_atendimento(self, atendente_id, duracao_minutos):
        atendente = self._buscar_atendente(atendente_id)

        if atendente is None:
            return "Erro: atendente nao encontrado."
        if not atendente.ocupado:
            return "Erro: este atendente nao possui atendimento em aberto."

        atendimento = self._buscar_atendimento_por_cliente_atendente(
            atendente.cliente_atual_id,
            atendente_id,
        )

        if atendimento is None:
            return "Erro: atendimento nao encontrado."

        atendimento.finalizado = True
        atendimento.duracao_minutos = duracao_minutos
        atendimento.data_finalizacao = datetime.now().isoformat(timespec="seconds")

        self.atendimentos_abertos.remove(atendimento)
        self.historico.append(atendimento)
        self.pilha_desfazer.empilhar(atendimento)

        atendente.ocupado = False
        atendente.cliente_atual_id = None

        self.salvar_dados()
        registrar_log(f"Atendimento {atendimento.atendimento_id} finalizado")
        return "Atendimento finalizado com sucesso."

    def historico_por_cliente(self, cliente_id):
        return busca_recursiva_historico(self.historico, cliente_id)

    def desfazer_ultima_finalizacao(self):
        atendimento = self.pilha_desfazer.desempilhar()

        if atendimento is None:
            return "Nao existe finalizacao para desfazer."

        if atendimento in self.historico:
            self.historico.remove(atendimento)

        atendimento.finalizado = False
        atendimento.data_finalizacao = None
        atendimento.duracao_minutos = None
        self.atendimentos_abertos.append(atendimento)

        cliente = self.buscar_cliente_por_id(atendimento.cliente_id)
        if cliente and cliente.prioridade:
            self.fila_prioridade.entrar(atendimento)
        else:
            self.fila_comum.entrar(atendimento)

        self.salvar_dados()
        registrar_log(f"Finalizacao desfeita: atendimento {atendimento.atendimento_id}")
        return "Ultima finalizacao desfeita com sucesso."

    def remover_clientes_inativos(self):
        removidos = 0

        for cliente in self.clientes:
            if not cliente.ativo and not self._cliente_tem_atendimento_aberto(cliente.cliente_id):
                if self.clientes_ativos.remover_por_id(cliente.cliente_id):
                    removidos += 1

        registrar_log(f"Clientes inativos removidos da lista encadeada: {removidos}")
        return f"{removidos} cliente(s) inativo(s) removido(s) da lista encadeada."

    def relatorio_tempo_medio(self):
        finalizados = [a for a in self.historico if a.finalizado and a.duracao_minutos]

        if not finalizados:
            return "Ainda nao existem atendimentos finalizados."

        total = sum(a.duracao_minutos for a in finalizados)
        media = total / len(finalizados)

        ordenados = merge_sort_por_duracao(finalizados)
        menor = ordenados[0].duracao_minutos
        maior = ordenados[-1].duracao_minutos

        return (
            f"Total de atendimentos: {len(finalizados)}\n"
            f"Tempo medio: {media:.2f} minutos\n"
            f"Menor duracao: {menor} minutos\n"
            f"Maior duracao: {maior} minutos"
        )

    def exportar_relatorio_csv(self):
        Path("reports").mkdir(exist_ok=True)
        caminho = Path("reports/relatorio_atendimentos.csv")

        with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow([
                "atendimento_id",
                "cliente_id",
                "atendente_id",
                "data_abertura",
                "data_finalizacao",
                "duracao_minutos",
            ])

            for atendimento in self.historico:
                escritor.writerow([
                    atendimento.atendimento_id,
                    atendimento.cliente_id,
                    atendimento.atendente_id,
                    atendimento.data_abertura,
                    atendimento.data_finalizacao,
                    atendimento.duracao_minutos,
                ])

        registrar_log("Relatorio CSV exportado")
        return caminho

    def buscar_cliente_por_id(self, cliente_id):
        return busca_binaria_clientes(self.clientes_ordenados, cliente_id)

    def listar_clientes(self):
        if not self.clientes_ordenados:
            print("Nenhum cliente cadastrado.")
            return

        for cliente in self.clientes_ordenados:
            print(cliente)

    def top_5_clientes_mais_atendidos(self):
        contagem = {}

        for atendimento in self.historico:
            contagem[atendimento.cliente_id] = contagem.get(atendimento.cliente_id, 0) + 1

        itens = []
        for cliente_id, total in contagem.items():
            cliente = self.buscar_cliente_por_id(cliente_id)
            nome = cliente.nome if cliente else "Cliente removido"
            itens.append({"cliente_id": cliente_id, "nome": nome, "total": total})

        itens.sort(key=lambda item: item["total"], reverse=True)
        return itens[:5]

    def alertas_tempo_espera(self, limite_minutos=30):
        alertas = []
        agora = datetime.now()

        for atendimento in self.atendimentos_abertos:
            abertura = datetime.fromisoformat(atendimento.data_abertura)
            espera = (agora - abertura).total_seconds() / 60

            if espera > limite_minutos:
                alertas.append(
                    f"Cliente {atendimento.cliente_id} aguardando ha {espera:.1f} minutos."
                )

        return alertas

    def _atualizar_estruturas(self):
        self.clientes_ordenados = insertion_sort_clientes_por_id(self.clientes)
        self.clientes_ativos.reconstruir(self.clientes)

        self.fila_prioridade = Fila()
        self.fila_comum = Fila()

        for atendimento in self.atendimentos_abertos:
            if atendimento.atendente_id is None:
                cliente = self.buscar_cliente_por_id(atendimento.cliente_id)
                if cliente and cliente.prioridade:
                    self.fila_prioridade.entrar(atendimento)
                else:
                    self.fila_comum.entrar(atendimento)

    def _buscar_atendente(self, atendente_id):
        for atendente in self.atendentes:
            if atendente.atendente_id == atendente_id:
                return atendente
        return None

    def _cliente_tem_atendimento_aberto(self, cliente_id):
        return any(
            atendimento.cliente_id == cliente_id
            for atendimento in self.atendimentos_abertos
        )

    def _buscar_atendimento_por_cliente_atendente(self, cliente_id, atendente_id):
        for atendimento in self.atendimentos_abertos:
            if (
                atendimento.cliente_id == cliente_id
                and atendimento.atendente_id == atendente_id
            ):
                return atendimento
        return None

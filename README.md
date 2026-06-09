# Sistema Completo de Atendimento e Analise

Projeto em Python para gerenciamento de atendimentos de uma clinica ou central de atendimento.

## Objetivo

O sistema controla clientes, atendentes, filas de atendimento, historico, relatorios e analise de desempenho.

## Funcionalidades

- Cadastro de clientes.
- Cadastro de atendentes.
- Abertura de atendimento.
- Fila comum.
- Fila de prioridade.
- Chamada do proximo cliente.
- Finalizacao de atendimento.
- Historico por cliente.
- Desfazer ultima finalizacao com pilha.
- Remover clientes inativos usando lista encadeada.
- Relatorio de tempo medio.
- Exportacao de relatorio em CSV.
- Busca rapida por cliente com busca binaria.
- Top 5 clientes mais atendidos.
- Alertas para tempo de espera alto.
- Persistencia em JSON.
- Logs de operacoes importantes.

## Como executar

No terminal, entre na pasta do projeto e rode:

```bash
python main.py
```

## Como executar os testes

```bash
python -m unittest discover tests
```

## Estrutura do projeto

```text
sistema_atendimento_analise/
├── main.py
├── requirements.txt
├── README.md
├── RELATORIO.md
├── data/
│   ├── dados.json
│   └── logs.txt
├── reports/
├── src/
│   ├── models/
│   ├── structures/
│   ├── services/
│   ├── data/
│   └── utils/
└── tests/
```

## Estruturas usadas

- Vetor ordenado: usado para clientes ordenados por ID.
- Busca binaria: usada para buscar cliente por ID.
- Vetor nao ordenado: usado no cadastro principal de clientes e atendentes.
- Fila comum: usada para clientes normais.
- Fila de prioridade: usada para clientes prioritarios.
- Pilha: usada para desfazer a ultima finalizacao.
- Lista encadeada: usada para controlar clientes ativos.
- Merge sort: usado para ordenar atendimentos no relatorio.
- Recursao: usada para buscar historico de atendimentos por cliente.

## Git sugerido

```bash
git init
git add README.md requirements.txt
git commit -m "docs: adicionar documentacao inicial"

git add src/models
git commit -m "feat: adicionar modelos principais"

git add src/structures
git commit -m "feat: implementar estruturas de dados"

git add src/services
git commit -m "feat: implementar regras de atendimento"

git add main.py
git commit -m "feat: criar interface de terminal"

git add tests
git commit -m "test: adicionar testes basicos"

git add data RELATORIO.md
git commit -m "docs: adicionar dados e relatorio"
```

## Como enviar ao GitHub

Crie um repositorio no GitHub e execute:

```bash
git remote add origin https://github.com/SEU_USUARIO/sistema-atendimento-analise.git
git branch -M main
git push -u origin main
```

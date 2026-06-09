# Relatorio tecnico

## Escolhas de estruturas

### Vetor nao ordenado

O vetor nao ordenado foi usado para armazenar os cadastros principais de clientes e atendentes. Essa estrutura e simples para inserir novos dados, pois a insercao no final tem custo O(1).

### Vetor ordenado e busca binaria

Para a busca rapida por cliente, o sistema mantem uma segunda lista de clientes ordenada por ID. Com isso, e possivel aplicar busca binaria, que tem complexidade O(log n).

A ordenacao dos clientes e feita com insertion sort, que tem complexidade O(n²), mas e simples e adequada para fins didaticos do projeto.

### Fila comum

A fila comum segue a regra FIFO: o primeiro cliente que entra e o primeiro a ser atendido. As operacoes principais de entrada e saida sao O(1).

### Fila de prioridade

A fila de prioridade guarda clientes prioritarios. Eles sempre sao chamados antes da fila comum, mas mantendo a ordem de chegada dentro da propria fila de prioridade.

### Pilha

A pilha e usada para desfazer a ultima finalizacao de atendimento. Como pilha segue LIFO, a ultima acao finalizada e a primeira a ser desfeita. Empilhar e desempilhar sao O(1).

### Lista encadeada

A lista encadeada armazena clientes ativos. A remocao de clientes inativos percorre a lista, com complexidade O(n), mostrando o uso pratico dessa estrutura.

### Ordenacao

O relatorio usa merge sort para ordenar atendimentos por duracao. O merge sort possui complexidade O(n log n), sendo eficiente para relatorios maiores.

### Recursao

A recursao foi aplicada na busca de historico por cliente. A funcao percorre a lista de atendimentos chamando a si mesma ate chegar ao final da lista.

## Big-O resumido

| Operacao | Estrutura | Complexidade |
|---|---|---|
| Cadastrar cliente | Vetor nao ordenado | O(1) |
| Ordenar clientes | Insertion sort | O(n²) |
| Buscar cliente por ID | Busca binaria | O(log n) |
| Abrir atendimento | Fila | O(1) |
| Chamar proximo | Fila prioridade/comum | O(1) |
| Finalizar atendimento | Lista de abertos | O(n) |
| Desfazer finalizacao | Pilha | O(1) |
| Remover inativos | Lista encadeada | O(n) |
| Ordenar relatorio | Merge sort | O(n log n) |
| Historico por cliente | Recursao | O(n) |

## Conclusao

O projeto atende aos requisitos obrigatorios, usando as principais estruturas de dados estudadas. A separacao em modulos facilita manutencao, testes e explicacao tecnica.

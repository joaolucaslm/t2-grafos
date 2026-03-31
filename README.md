# Trabalho Prático 2 - Grafo do Cavalo (3x3)


Este trabalho implementa, em Python, um programa que modela o grafo do movimento do **cavalo** em um tabuleiro de xadrez **3x3**.

Cada **casa** do tabuleiro é tratada como um **vértice** e duas casas são ligadas por uma **aresta** sempre que o cavalo pode sair de uma casa e chegar na outra em um único movimento válido.

## Vídeo Explicativo
[Vídeo explicativo ](https://youtu.be/B23XxpGXytM)

## Estrutura do projeto (obrigatória)
Este repositório segue a estrutura pedida no enunciado:

`dados/entrada.txt`
: entrada do grafo (formato semelhante ao usado em `algs4`).

`src/main.py`
: ponto de entrada do programa. É ele que lê o arquivo de entrada e imprime todas as respostas solicitadas.

`src/graph.py`
: estrutura de grafo (lista de adjacência) e leitura/adicionar arestas.

`src/cc.py`
: detecção/enumeração de **componentes conexas** usando busca em profundidade (DFS).

`src/cycle.py`
: detecção de **ciclo** em grafo não-direcionado e reconstrução de um ciclo encontrado.

`src/__init__.py`
: só para permitir imports relativos quando o projeto é executado como módulo/pacote.

## Modelo do grafo (cavalo 3x3)

### Numeração dos vértices
Os vértices são numerados na ordem de leitura do tabuleiro:
da esquerda para a direita e de cima para baixo.

Assim, considerando coordenadas `(linha, coluna)`:
- `(0,0) -> 0`
- `(0,1) -> 1`
- `(0,2) -> 2`
- `(1,0) -> 3`
- ...
- `(2,2) -> 8`

### Arestas (lista manual)
A lista de arestas do grafo do cavalo 3x3 foi construída manualmente (conforme o enunciado), ligando `v` e `w` sempre que existe um movimento do cavalo de uma casa para a outra em 1 passo.

O arquivo `dados/entrada.txt` já contém a lista de arestas para o tabuleiro 3x3, no formato exigido.

## Entrada (formato tipo algs4)
O programa lê `dados/entrada.txt` com:

1. Linha 1: `V` (número de vértices)
2. Linha 2: `E` (número de arestas)
3. Próximas `E` linhas: pares `v w` (arestas)

Observação: o grafo é tratado como **não-direcionado** (quando uma aresta `v w` aparece, o grafo considera a ligação entre `v` e `w` nos dois sentidos).

## Algoritmos usados (o que cada parte faz)
1. **Lista de adjacência**
   - A partir do `Graph`, o programa imprime `v: vizinhos` para cada vértice `v`.

2. **Componentes conexas**
   - Usa **DFS** para marcar quais vértices pertencem à mesma componente.
   - Imprime o total de componentes e os vértices de cada uma.

3. **Distância mínima entre 0 e 8**
   - `(0,0)` corresponde ao vértice `0` e `(2,2)` corresponde ao vértice `8`.
   - Usa **BFS** (busca em largura) que encontra a menor quantidade de movimentos entre dois vértices em grafo não-pesado.

4. **Ciclo**
   - Detecta se o grafo possui ciclo e, se houver, reconstrói um ciclo encontrado.
   - Também imprime uma análise de complexidade de tempo e espaço.

## Como executar
No diretório `t2`, execute:

```powershell
python .\src\main.py
```

## Saída esperada
Ao rodar o programa, ele imprime (na ordem do enunciado):

- Lista de adjacência do grafo do cavalo 3x3
- Número de componentes conexas e a listagem de vértices de cada componente
- Distância mínima entre `(0,0)` e `(2,2)`
- Se o grafo possui ciclo (`Sim`/`Não`)
- Um ciclo encontrado (apenas quando existir), e a complexidade `O(V + E)` (tempo) e `O(V)` (espaço)


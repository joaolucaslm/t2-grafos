from __future__ import annotations

import os
import sys
from collections import deque
from typing import List, Tuple

try:
    from .cc import CC
    from .cycle import Cycle
    from .graph import Graph
except ImportError:  # permite execução como script (sem pacote)
    from cc import CC
    from cycle import Cycle
    from graph import Graph


def read_graph_from_file(path: str) -> Graph:
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline().strip()
        if not first:
            raise ValueError("Entrada vazia.")
        V = int(first)

        E_line = f.readline().strip()
        E = int(E_line)

        g = Graph(V)
        for _ in range(E):
            line = f.readline().strip()
            while line == "":
                # permite linhas em branco acidentais
                line = f.readline().strip()
            v_str, w_str = line.split()
            g.add_edge(int(v_str), int(w_str))
        return g


def shortest_distance_bfs(G: Graph, source: int, target: int) -> int:
    dist = [-1 for _ in range(G.V)]
    dist[source] = 0
    q: deque[int] = deque([source])

    while q:
        v = q.popleft()
        if v == target:
            return dist[v]
        for w in G.neighbors(v):
            if dist[w] == -1:
                dist[w] = dist[v] + 1
                q.append(w)

    return dist[target]


def main() -> None:
    # Garante que caracteres acentuados sejam exibidos corretamente no Windows.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    base_dir = os.path.dirname(__file__)
    data_path = os.path.abspath(os.path.join(base_dir, "..", "dados", "entrada.txt"))

    G = read_graph_from_file(data_path)

    # 1) Lista de adjacência
    for line in G.adjacency_list_lines():
        print(line)

    # 2) Componentes conexas
    cc = CC.from_graph(G)
    print(f"Componentes conexas: {cc.count}")
    components = cc.component_vertices(G)
    for i in range(cc.count):
        verts = " ".join(map(str, components[i]))
        print(f"Vértices da componente {i}: {verts}")

    # 3) Distância mínima entre (0,0) e (2,2)
    # No enunciado, (0,0) -> 0 e (2,2) -> 8 (numeração por leitura).
    source, target = 0, 8
    d = shortest_distance_bfs(G, source, target)
    print(f"Distância mínima entre (0,0) e (2,2): {d}")

    # 4) Ciclo + complexidade
    cycle = Cycle.from_graph(G)
    possui_ciclo = "Sim" if cycle.has_cycle else "Não"
    print(f"O grafo possui ciclo: {possui_ciclo}")
    print("Complexidade (tempo): O(V + E)")
    print("Complexidade (espaço): O(V)")

    if cycle.has_cycle and cycle.cycle_vertices is not None:
        ciclo = " ".join(map(str, cycle.cycle_vertices))
        print(f"Um ciclo encontrado: {ciclo}")


if __name__ == "__main__":
    main()


from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List


@dataclass
class Graph:
    """
    Grafo não-direcionado (pode ter múltiplas arestas se o input tiver).
    Representação via lista de adjacência.
    """

    V: int

    def __post_init__(self) -> None:
        self.E = 0
        self.adj: List[List[int]] = [[] for _ in range(self.V)]

    def add_edge(self, v: int, w: int) -> None:
        v = int(v)
        w = int(w)
        self.adj[v].append(w)
        self.adj[w].append(v)
        self.E += 1

    def neighbors(self, v: int) -> Iterable[int]:
        return self.adj[v]

    def adjacency_list_lines(self) -> List[str]:
        """
        Formato idêntico ao usado no algs4 (um vértice por linha):
          v: w1 w2 ...
        A ordem dos vizinhos é decrescente para ficar determinístico.
        """
        lines: List[str] = []
        for v in range(self.V):
            neigh = sorted(self.adj[v], reverse=True)
            if neigh:
                lines.append(f"{v}: " + " ".join(map(str, neigh)))
            else:
                lines.append(f"{v}:")
        return lines


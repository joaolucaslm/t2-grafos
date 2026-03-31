from __future__ import annotations

from dataclasses import dataclass
from typing import List

try:
    from .graph import Graph
except ImportError:  # permite execução como script (sem pacote)
    from graph import Graph


@dataclass
class CC:
    """
    Componentes conexas via DFS.
    """

    marked: List[bool]
    id: List[int]
    count: int

    @classmethod
    def from_graph(cls, G: Graph) -> "CC":
        marked = [False for _ in range(G.V)]
        comp_id = [-1 for _ in range(G.V)]
        count = 0

        # DFS iterativa para evitar profundidade excessiva.
        for s in range(G.V):
            if marked[s]:
                continue
            stack = [s]
            marked[s] = True
            comp_id[s] = count

            while stack:
                v = stack.pop()
                for w in G.neighbors(v):
                    if not marked[w]:
                        marked[w] = True
                        comp_id[w] = count
                        stack.append(w)

            count += 1

        return cls(marked=marked, id=comp_id, count=count)

    def connected(self, v: int, w: int) -> bool:
        return self.id[v] == self.id[w]

    def component_vertices(self, G: Graph) -> List[List[int]]:
        comps: List[List[int]] = [[] for _ in range(self.count)]
        for v in range(G.V):
            comps[self.id[v]].append(v)
        for i in range(self.count):
            comps[i].sort()
        return comps


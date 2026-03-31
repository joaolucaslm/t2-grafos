from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

try:
    from .graph import Graph
except ImportError:  # permite execução como script (sem pacote)
    from graph import Graph


@dataclass
class Cycle:
    """
    Detecta um ciclo em grafo não-direcionado e retorna um ciclo encontrado.
    """

    marked: List[bool]
    in_stack: List[bool]
    parent: List[int]
    has_cycle: bool
    cycle_vertices: Optional[List[int]]

    @classmethod
    def from_graph(cls, G: Graph) -> "Cycle":
        marked = [False for _ in range(G.V)]
        in_stack = [False for _ in range(G.V)]
        parent = [-1 for _ in range(G.V)]
        obj = cls(
            marked=marked,
            in_stack=in_stack,
            parent=parent,
            has_cycle=False,
            cycle_vertices=None,
        )

        for s in range(G.V):
            if obj.has_cycle:
                break
            if not obj.marked[s]:
                obj._dfs(G, s)

        return obj

    def _dfs(self, G: Graph, v: int) -> None:
        self.marked[v] = True
        self.in_stack[v] = True

        for w in sorted(G.neighbors(v)):
            if self.has_cycle:
                return

            if not self.marked[w]:
                self.parent[w] = v
                self._dfs(G, w)
            elif self.in_stack[w] and w != self.parent[v]:
                # Encontramos um back-edge para um ancestral -> existe um ciclo.
                cycle_path = [v]
                x = v
                while x != w:
                    x = self.parent[x]
                    cycle_path.append(x)
                # cycle_path: v -> ... -> w (inclusive)
                cycle_vertices = list(reversed(cycle_path))  # w -> ... -> v
                cycle_vertices.append(w)  # fecha o ciclo

                self.has_cycle = True
                self.cycle_vertices = cycle_vertices
                return

        self.in_stack[v] = False


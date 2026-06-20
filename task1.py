from collections import deque, defaultdict


class EdmondsKarp:
    def __init__(self):
        self.graph = defaultdict(dict)

    def add_edge(self, u, v, capacity):
        self.graph[u][v] = capacity
        self.graph[v].setdefault(u, 0)

    def bfs(self, s, t, parent):
        visited = {s}
        queue = deque([s])

        while queue:
            u = queue.popleft()
            for v, cap in self.graph[u].items():
                if v not in visited and cap > 0:
                    visited.add(v)
                    parent[v] = u
                    if v == t:
                        return True
                    queue.append(v)
        return False

    def max_flow(self, source, sink):
        parent = {}
        flow = 0

        while self.bfs(source, sink, parent):
            path_flow = float("inf")
            v = sink

            while v != source:
                u = parent[v]
                path_flow = min(path_flow, self.graph[u][v])
                v = u

            v = sink
            while v != source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = u

            flow += path_flow

        return flow

def build_logistics_graph():
    ek = EdmondsKarp()

    SOURCE = "S"
    SINK = "F"

    # Джерело → термінали
    ek.add_edge(SOURCE, "T1", 60)
    ek.add_edge(SOURCE, "T2", 55)

    # Термінали → склади
    ek.add_edge("T1", "W1", 25)
    ek.add_edge("T1", "W2", 20)
    ek.add_edge("T1", "W3", 15)
    ek.add_edge("T2", "W3", 15)
    ek.add_edge("T2", "W4", 30)
    ek.add_edge("T2", "W2", 10)

    # Склади → магазини
    warehouse_to_shops = [
        ("W1", "M1", 15),
        ("W1", "M2", 10),
        ("W1", "M3", 20),
        ("W2", "M4", 15),
        ("W2", "M5", 10),
        ("W2", "M6", 25),
        ("W3", "M7", 20),
        ("W3", "M8", 15),
        ("W3", "M9", 10),
        ("W4", "M10", 20),
        ("W4", "M11", 10),
        ("W4", "M12", 15),
        ("W4", "M13", 5),
        ("W4", "M14", 10),
    ]

    for warehouse, shop, capacity in warehouse_to_shops:
        ek.add_edge(warehouse, shop, capacity)
        ek.add_edge(shop, SINK, capacity)

    return ek, SOURCE, SINK

if __name__ == "__main__":
    ek, source, sink = build_logistics_graph()
    max_flow = ek.max_flow(source, sink)
    print(f"Максимальний потік: {max_flow}")

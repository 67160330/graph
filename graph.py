import matplotlib.pyplot as plt
import networkx as nx
from collections import deque

class graph_structure:
    def __init__(self):
        self.graph = {}

    def add_edge(self, node, neighbor):
        if node not in self.graph:
            self.graph[node] = []
        if neighbor not in self.graph:
            self.graph[neighbor] = []
        self.graph[node].append(neighbor)

    def show_graph(self):
        for node, neighbors in self.graph.items():
            print(f"{node}: {neighbors}")

    def plot_graph(self, highlight_nodes=None, edges=None, title="Graph Structure"):
        """Plot graph in a clean directed style (เหมือนภาพตัวอย่างที่คุณส่ง)"""
        G = nx.DiGraph()
        if edges:
            G.add_edges_from(edges)
        else:
            for n, nbrs in self.graph.items():
                for nb in nbrs:
                    G.add_edge(n, nb)

        pos = nx.shell_layout(G)
        plt.figure(figsize=(6, 4))

        node_colors = []
        for n in G.nodes():
          if highlight_nodes and n in highlight_nodes:
             node_colors.append("#87CEEB")
          else:
              node_colors.append("#F08080 ")

        nx.draw(
            G, pos,
            with_labels=True,
            node_color=node_colors,
            node_size=1800,
            font_size=12,
            font_weight="bold",
            arrows=True,
            arrowsize=20,
            edge_color="gray",
            width=1.2
        )
        plt.title(title)
        plt.axis("off")
        plt.show()

    def bfs(self, start):
        visited = set()
        queue = deque([start])
        order = []
        edges = []

        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                order.append(node)
                for neighbor in self.graph[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
                        edges.append((node, neighbor))

        print("BFS order:", order)
        self.plot_graph(highlight_nodes=order, edges=edges, title="BFS Result")

    def dfs(self, start):
        visited = set()
        stack = [start]
        order = []
        edges = []

        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                order.append(node)
                for neighbor in reversed(self.graph[node]):
                    if neighbor not in visited:
                        stack.append(neighbor)
                        edges.append((node, neighbor))

        print("DFS order:", order)
        self.plot_graph(highlight_nodes=order, edges=edges, title="DFS Result")


if __name__ == "__main__":
    g = graph_structure()
    g.add_edge('A', 'B')
    g.add_edge('A', 'C')
    g.add_edge('B', 'D')
    g.add_edge('C', 'E')

    print("Graph Structure:")
    g.show_graph()

    print("\nStarting BFS:")
    g.bfs('A')

    print("\nStarting DFS:")
    g.dfs('A')

import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# Беремо за основу код з Завдання1

cafe_chain = nx.Graph()
cafe_chain.add_nodes_from(["Warehouse", "ServiceCenter", "Hub1", "Hub2", "Cafe1", "Cafe2", "Cafe3", "Cafe4", "Cafe5", "Cafe6", "Cafe7"])
cafe_chain.add_edges_from([
    ("Warehouse", "Hub1"), 
    ("Warehouse", "Hub2"), 
    ("ServiceCenter", "Hub1"),
    ("ServiceCenter", "Hub2"),
    ("Hub1", "Hub2"), 
    ("Hub1", "Cafe1"), 
    ("Hub1", "Cafe2"), 
    ("Hub1", "Cafe3"), 
    ("Hub1", "Cafe4"), 
    ("Hub2", "Cafe5"), 
    ("Hub2", "Cafe6"), 
    ("Hub2", "Cafe7"), 
    ("Cafe2", "Cafe3"),
    ("Cafe3", "Cafe5"),
    ("Cafe6", "Cafe7"),
    ])

options = {
    "node_color": "green",
    "edge_color": "lightblue",
    "node_size": 2000,
    "width": 3,
    "with_labels": True
}

pos = nx.shell_layout(cafe_chain, [["Warehouse", "ServiceCenter"], ["Hub1", "Hub2"], ["Cafe1", "Cafe2", "Cafe3", "Cafe4", "Cafe5", "Cafe6", "Cafe7"]])

nx.draw(cafe_chain, pos, **options)
plt.show()

''' Виконання Завдання 2 '''
# Реалізація DFS для пошуку шляху
def dfs_path(graph, start, goal, path = None,  visited = None):
    if visited is None:
        visited = set()
    if path is None:
        path = [start]
    if start == goal:
        return path
    
    visited.add(start)

    for neighbor in graph.neighbors(start):
        if neighbor not in visited:
            result = dfs_path(graph, neighbor, goal, path + [neighbor], visited)
            if result:
                return result
    return None

dfs_result = dfs_path(cafe_chain, "Warehouse", "Cafe5")
print("DFS шлях:", dfs_result)


# Реалізація BFS для пошуку шляху

def bfs_path(graph, start, goal):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path
        
        for neighbor in graph.neighbors(node):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
        
    return None

bfs_result = bfs_path(cafe_chain, "Warehouse", "Cafe5")

print("BFS шлях: ", bfs_result)


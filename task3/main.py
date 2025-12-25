import networkx as nx
import matplotlib.pyplot as plt

'''
Беремо за основу граф з Завдання1 та додаємо ваги до ребер
Для наочності у графі відоьражено ваги ребер, які інтерпретуються як час доставки між логістичними обʼєктами
'''
cafe_chain = nx.Graph()
cafe_chain.add_nodes_from(["Warehouse", "ServiceCenter", "Hub1", "Hub2", "Cafe1", "Cafe2", "Cafe3", "Cafe4", "Cafe5", "Cafe6", "Cafe7"])
weighted_edges = [
    ("Warehouse", "Hub1", 5), 
    ("Warehouse", "Hub2", 6), 
    ("ServiceCenter", "Hub1", 4),
    ("ServiceCenter", "Hub2", 5),
    ("Hub1", "Hub2", 3), 
    ("Hub1", "Cafe1", 4), 
    ("Hub1", "Cafe2", 3), 
    ("Hub1", "Cafe3", 6), 
    ("Hub1", "Cafe4", 5), 
    ("Hub2", "Cafe5", 4), 
    ("Hub2", "Cafe6", 6), 
    ("Hub2", "Cafe7", 5), 
    ("Cafe2", "Cafe3", 2),
    ("Cafe3", "Cafe5", 7),
    ("Cafe6", "Cafe7", 2),
    ]
cafe_chain.add_weighted_edges_from(weighted_edges)

options = {
    "node_color": "green",
    "edge_color": "lightblue",
    "node_size": 2000,
    "width": 3,
    "with_labels": True
}

pos = nx.shell_layout(cafe_chain, [["Warehouse", "ServiceCenter"], ["Hub1", "Hub2"], ["Cafe1", "Cafe2", "Cafe3", "Cafe4", "Cafe5", "Cafe6", "Cafe7"]])
edge_labels = nx.get_edge_attributes(cafe_chain, "weight")
print(edge_labels)

nx.draw(cafe_chain, pos, **options)
nx.draw_networkx_edge_labels(
    cafe_chain,
    pos,
    edge_labels=edge_labels,
    font_size=10)
plt.show()

def dijkstra(graph: nx.Graph, start):
    distances = {v:float('inf') for v in graph.nodes}
    previous = {v: None for v in graph.nodes}
    distances[start] = 0
    unvisited = set(graph.nodes)

    while unvisited:
        current = min(unvisited, key = lambda v: distances[v])
        if distances[current] == float('inf'):
            break

        for neighbor in graph.neighbors(current):
            weight = graph[current][neighbor]["weight"]            
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
        
        unvisited.remove(current)
    
    return distances, previous

distances, previous = dijkstra(cafe_chain, "Warehouse")

print(distances)
print(previous)

def reconstruct_path(previous, start, goal):
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = previous[cur]
    path.reverse()
    return path if path and path[0] == start else None

distances, previous = dijkstra(cafe_chain, "Warehouse")
path_to_cafe5 = reconstruct_path(previous, "Warehouse", "Cafe5")

print("Distance to Cafe5:", distances["Cafe5"])
print("Path to Cafe5:", path_to_cafe5)

import networkx as nx
import matplotlib.pyplot as plt

'''
Завдання 1
Для виконання завдання використано модель логістики мережі кавʼярень,
яка складається з центрального складу (Warehouse), двох логістичних хабів (Hub1, Hub2),
сервісного центру (ServiceCenter) та семи кавʼярень.
Граф моделює постачання продукції та сервісне обслуговування кавʼярень у місті.
Вершини відповідають логістичним обʼєктам, а ребра — маршрутам постачання та обслуговування.
Для аналізу графа обчислюються основні характеристики: кількість вершин і ребер,
ступінь вершин та показник closeness centrality, який дозволяє оцінити,
наскільки кожна вершина є "близькою" до інших у мережі.
'''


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

print("Кількість вершин: ", cafe_chain.number_of_nodes())
print("Кількість ребер: ", cafe_chain.number_of_edges())

print("\nСтупінь вершин:")
for node, degree in cafe_chain.degree():
    print(f"{node}: {degree}")

closeness_centrality = nx.closeness_centrality(cafe_chain)

print("\nCloseness centrality вершин:")
for node, value in closeness_centrality.items():
    print(f"{node}: {value:.3f}")
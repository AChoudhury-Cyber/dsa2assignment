import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

edges = [
    ('A', 'B', 2),
    ('A', 'C', 3),
    ('B', 'C', 1),
    ('B', 'D', 4),
    ('C', 'D', 2),
    ('C', 'E', 3),
    ('D', 'E', 2),
    ('D', 'F', 3),
    ('E', 'F', 1),
    ('E', 'G', 4),
    ('F', 'G', 2)
]

G.add_weighted_edges_from(edges)

pos = nx.spring_layout(G)      
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'))

plt.show()

#Kruskal's MST

sorted_edges = sorted(G.edges(data=True), key=lambda x: x[2]['weight'])

MST = nx.Graph()
MST.add_nodes_from(G.nodes())

print("Step-by-step creation of the MST using Kruskal's Algorithm:\n")

for u, v, data in sorted_edges:
    w = data['weight']

    MST.add_edge(u, v, weight=w)

    if nx.is_tree(MST):
        print(f"Added edge ({u}, {v}) with weight {w}")
    else:
        MST.remove_edge(u, v)

print("\nCurrent MST edges:")
print(MST.edges(data=True))

plt.figure(3)
nx.draw(MST, pos, with_labels=True, node_color='lightgreen', node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(MST, pos, edge_labels=nx.get_edge_attributes(MST, 'weight'))
plt.title("Final Minimum Spanning Tree using Kruskal's Algorithm")
plt.show()


import networkx as nx
import matplotlib.pyplot as plt

G2 = nx.Graph()

edges2 = [
    ('H', 'I', 4),
    ('H', 'J', 2),
    ('H', 'K', 5),
    ('I', 'J', 1),
    ('J', 'K', 3),
    ('I', 'L', 2),
    ('J', 'L', 4),
    ('K', 'L', 1),
    ('K', 'M', 6),
    ('L', 'M', 2)
]

G2.add_weighted_edges_from(edges2)

pos2 = nx.spring_layout(G2, seed=10)


plt.figure(1)
nx.draw(G2, pos2, with_labels=True, node_color='lightblue', node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(G2, pos2, edge_labels=nx.get_edge_attributes(G2, 'weight'))
plt.title("Graph 2: Original Weighted Graph")
plt.show()

# Kruskal MST 
sorted_edges2 = sorted(G2.edges(data=True), key=lambda x: x[2]['weight'])

MST2 = nx.Graph()
MST2.add_nodes_from(G2.nodes())

print("\nGraph 2 - Kruskal Step-by-step:\n")

for u, v, data in sorted_edges2:
    w = data['weight']
    MST2.add_edge(u, v, weight=w)

    if nx.is_tree(MST2):
        print(f"Added edge ({u}, {v}) with weight {w}")
        if MST2.number_of_edges() == G2.number_of_nodes() - 1:
            break
    else:
        MST2.remove_edge(u, v)

print("\nFinal MST edges for Graph 2:")
print(list(MST2.edges(data=True)))

plt.figure(2)
nx.draw(MST2, pos2, with_labels=True, node_color='lightgreen', node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(MST2, pos2, edge_labels=nx.get_edge_attributes(MST2, 'weight'))
plt.title("Graph 2: Final MST (Kruskal)")
plt.show()

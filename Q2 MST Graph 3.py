import networkx as nx
import matplotlib.pyplot as plt

#Graph 3 
G3 = nx.Graph()

edges3 = [
    ('P', 'Q', 2),
    ('P', 'R', 6),
    ('P', 'S', 3),
    ('Q', 'R', 1),
    ('Q', 'T', 4),
    ('R', 'S', 2),
    ('R', 'T', 5),
    ('S', 'T', 3),
    ('S', 'U', 4),
    ('T', 'U', 2)
]

G3.add_weighted_edges_from(edges3)

pos3 = nx.spring_layout(G3, seed=30)

plt.figure(1)
nx.draw(G3, pos3, with_labels=True, node_color='lightblue', node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(G3, pos3, edge_labels=nx.get_edge_attributes(G3, 'weight'))
plt.title("Graph 3: Original Weighted Graph")
plt.show()

#Kruskal MST

sorted_edges3 = sorted(G3.edges(data=True), key=lambda x: x[2]['weight'])

MST3 = nx.Graph()
MST3.add_nodes_from(G3.nodes())

print("\nGraph 3 - Kruskal Step-by-step:\n")

for u, v, data in sorted_edges3:
    w = data['weight']
    MST3.add_edge(u, v, weight=w)

    if nx.is_tree(MST3):
        print(f"Added edge ({u}, {v}) with weight {w}")
        if MST3.number_of_edges() == G3.number_of_nodes() - 1:
            break
    else:
        MST3.remove_edge(u, v)

print("\nFinal MST edges for Graph 3:")
print(list(MST3.edges(data=True)))

plt.figure(2)
nx.draw(MST3, pos3, with_labels=True, node_color='lightgreen', node_size=2000, font_size=12)
nx.draw_networkx_edge_labels(MST3, pos3, edge_labels=nx.get_edge_attributes(MST3, 'weight'))
plt.title("Graph 3: Final MST (Kruskal)")
plt.show()

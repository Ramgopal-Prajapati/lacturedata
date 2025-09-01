import networkx as nx
import matplotlib.pyplot as plt

# Define the directed graph
G = nx.DiGraph()

# Define vertices
nodes = ['x1=1', 'x2=2', 'x3=3', 'x4=4']
G.add_nodes_from(nodes)

# Define directed edges based on mapping and graph structure
edges = [('x1=1', 'x2=2'), ('x2=2', 'x3=3'), ('x3=3', 'x4=4'), ('x4=4', 'x1=1')]
G.add_edges_from(edges)

# Define the layout
pos = {
    'x1=1': (0, 0),
    'x2=2': (1, 1),
    'x3=3': (2, 0),
    'x4=4': (1, -1)
}

# Draw the graph
plt.figure(figsize=(6, 6))
nx.draw(G, pos, with_labels=True, arrows=True, node_size=2000,
node_color='skyblue', font_size=12, font_weight='bold',
arrowstyle='-|>', arrowsize=20)
plt.title("Directed Graph Representing Mapping $T$ on $X$")
plt.axis('off')
plt.show()


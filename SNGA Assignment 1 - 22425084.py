# import libraries
import networkx as nx
import matplotlib.pyplot as plt

# create graph
DG = nx.DiGraph()

# create relationships
edges = [('Gilbert', 'Philip'), ('Philip', 'Gilbert'), 
         ('Gilbert', 'Lawrence'), ('Lawrence', 'Gilbert'), 
         ('Gilbert', 'Leonard'), ('Leonard', 'Gilbert'), 
         ('Lawrence', 'Leonard'), ('Leonard', 'Lawrence'),
         ('Francis', 'Gilbert'), ('Gilbert', 'Francis'),
         ('Francis', 'Philip'), ('Leonard', 'Philip'),
         ('Lawrence', 'Philip')]

DG.add_edges_from(edges)

# add new node
DG.add_nodes_from(['Edem', 'Charles'])

# number of nodes and edges
number_of_nodes = DG.number_of_nodes()
print(f"Number of Nodes: {number_of_nodes}")

number_of_edges = DG.number_of_edges()
print(f"Number of Edges: {number_of_edges}")

# degree distribution
degrees = DG.degree()
print("Degree distribution:")
for node, degree in degrees:
    print(f"{node} - {degree}")

# check for isolated nodes
isolated_nodes = list(nx.isolates(DG))
print("Isolated Nodes:")
for node in isolated_nodes:
    print(f"{node}")

# draw the network
plt.figure(figsize = (10,10))
nx.draw(DG, with_labels = True, node_size = 2000, font_size = 8)
plt.title('Relationship Network of Research Group Members', fontsize = 15)
plt.show()

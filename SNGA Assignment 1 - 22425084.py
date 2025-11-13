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

# draw the network
plt.figure(figsize = (10,10))
nx.draw(DG, with_labels = True, node_size = 2000, font_size = 8)
plt.title('Relationship Network of Research Group Members', fontsize = 15)
plt.show()
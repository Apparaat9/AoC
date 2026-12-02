import networkx as nx
from math import prod

data = open('input/day_25.txt').read().replace(':','').splitlines()
G = nx.Graph()

for point in data:
    v1, *vs = point.split()
    for v in vs:
        G.add_edge(v1, v)

G.remove_edges_from(nx.minimum_edge_cut(G))
print(prod(len(x) for x in nx.connected_components(G)))


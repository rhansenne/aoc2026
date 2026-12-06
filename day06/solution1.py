import math, networkx as nx

gridsize=0
G = nx.Graph()
for instr in open('input.txt', 'r').readlines():
    n1=instr[:instr.index('-')]
    for n2 in instr[instr.index('-')+1:].strip().split(','):
        G.add_edge(n1, n2)

#determine grid corners (these have only 2 neighbors)
corners=[n for n in G.nodes() if len([*G.neighbors(n)])==2]

#determine shortest path between any corner and the center node
sp_center=math.sqrt(G.number_of_nodes())-1

#find node for which path lengths to each corner correspond with shortest path
for n in G.nodes():
    if all([nx.shortest_path_length(G, n, c) == sp_center for c in corners]):
        print(n)
        break
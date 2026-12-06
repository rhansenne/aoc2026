import networkx as nx

id = '2026'
lights = [('1',47,30),('2',29,59),('3',56,35)] 

G = nx.Graph()
for instr in open('input.txt', 'r').readlines():
    n1=instr[:instr.index('-')]
    for n2 in instr[instr.index('-')+1:].strip().split(','):
        G.add_edge(n1, n2)

co = [(x,y) for x in range(0,100) for y in range(0,100)]
# filter: the shortest path between each two lights should be the sum of the absolute differences of their x and y coordinates
for l in lights:
    co = set(filter(lambda c: abs(c[0]-l[1])+abs(c[1]-l[2])==nx.shortest_path_length(G, l[0], id), co))
print(co) #still leaves several options -> try them all. There must be a cleaner way to narrow down to exactly one however...

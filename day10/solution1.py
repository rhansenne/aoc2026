import networkx as nx
result=1
for r in open('input.txt').read().split('\n\n'):
    region=[list(l.strip()) for l in r.split('\n')]
    G = nx.Graph()
    robots=set()
    shelters=set()
    for i in range(len(region)):
        for j in range(len(region[0])):        
            if region[i][j]=='@':
                robots.add((i,j))
            elif region[i][j]=='S':
                shelters.add((i,j))
            if region[i][j] in {'.','@','S'}:
                if i>0 and region[i-1][j] in {'.','@','S'}:
                    G.add_edge((i,j),(i-1,j))
                if j>0 and region[i][j-1] in {'.','@','S'}:
                    G.add_edge((i,j),(i,j-1))
    moves=0                
    for r in robots:
        for s in shelters:
            if nx.has_path(G, r, s):
                moves+=nx.shortest_path_length(G, r, s)
    result*=moves
print(result)
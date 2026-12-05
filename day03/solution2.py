map=[list(l.strip()) for l in open('input.txt', 'r').readlines()]
cnt=0
max_i=len(map)-1
max_j=len(map[0])-1
for i in range(max_i):
    for j in range(max_j):
        for size in range(1,max_i-i+1):
            for rot in range(0,max_i-i+1):
                if j+size<=max_j and i+size<=max_i and j-rot>=0 and i+size+rot<=max_i and map[i][j]==map[i+rot][j+size]==map[i+size][j-rot]==map[i+size+rot][j+size-rot]=='#':
                    cnt+=1
print(cnt)
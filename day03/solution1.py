map=[list(l.strip()) for l in open('input.txt', 'r').readlines()]
cnt=0
max_i=len(map)-1
max_j=len(map[0])-1
for i1 in range(max_i):
    for i2 in range(i1+1,max_i+1):
        for j1 in range(max_j):
            j2=j1+(i2-i1)
            if j2<=max_j and map[i1][j1]==map[i1][j2]==map[i2][j1]==map[i2][j2]=='#':
                cnt+=1
print(cnt)
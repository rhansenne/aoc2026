waypoints='roygbv'
program=open('input.txt', 'r').readline()

rearranged=[]
for w in 'rvbgyo':
    rearranged+=[w for i in range(program.count(w))]

d=w=0
for p in rearranged:
    while True:
        w=(w+1)%len(waypoints)
        d+=1
        if waypoints[w]==p:
            break
print(d)
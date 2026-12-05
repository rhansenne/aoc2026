waypoints='roygbv'
d=w=0
for p in open('input.txt', 'r').readline():
    while True:
        w=(w+1)%len(waypoints)
        d+=1
        if waypoints[w]==p:
            break
print(d)

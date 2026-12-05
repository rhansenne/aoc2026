import math
freq={}
for l in open('input.txt', 'r').readlines():
    id=int(l)
    if id in freq.keys():
        freq.update({id: freq[id]+1})
    else:
        freq[id]=1
freq = sorted(freq.items(), key=lambda kv: -kv[1])
print(math.prod((freq[i][0] for i in range(3))))
import re

p_between = re.compile('([A-Z]+) is between ([A-Z]+) and ([A-Z]+)')
p_at = re.compile('([A-Z]+) is at (\d+),(\d+)')
p_from = re.compile('([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)')

locs={}
while not 'SHOVEL' in locs:
    for loc in open('input.txt', 'r').readlines():
        if p_between.match(loc):
            m = p_between.search(loc)
            a,b,c=m.group(1),m.group(2),m.group(3)
            if (not a in locs) and b in locs and c in locs:
                locs[a]=((locs[b][0]+locs[c][0])/2,(locs[b][1]+locs[c][1])/2)
        elif p_at.match(loc):
            m = p_at.search(loc)
            a,x,y=m.group(1),int(m.group(2)),int(m.group(3))
            if not a in locs:
                locs[a]=(x,y)
        elif p_from.match(loc):
            m = p_from.search(loc)
            a,x,y,b=m.group(1),int(m.group(2)),int(m.group(3)),m.group(4)
            if not a in locs and b in locs:
                locs[a]=(locs[b][0]+x,locs[b][1]+y)
                
print(locs['SHOVEL'])
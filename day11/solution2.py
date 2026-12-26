import re, portion as P
pat = re.compile('acc = ([-ac\\d]+) [\\+-] ([-ac\\d]+)( if acc )?([\\<\\>])?( )?([-\\d]+)?')

# create a discrete interval type that automatically merges adjacent intervals
D = P.create_api(type("IntInterval", (P.AbstractDiscreteInterval,), {"_step": 1}))

# process instructions in reverse order and track possible previous acc values as intervals 
# (since the set of possible values grows way too large to track individually)
acc=D.singleton(2026)
for instr in reversed(open('input.txt', 'r').readlines()):
    print(instr)
    m = pat.search(instr)
    v1,v2,comp,v3= m.group(1), m.group(2),m.group(4), m.group(6)    
    v3 = int(m.group(6)) if m.group(6) is not None else 0    
    prev=D.empty() 
    for interval in acc:
        il,iu = interval.lower,interval.upper
        pl,pu = (il-int(v2),iu-int(v2)) if v1=='acc' else (int(v1)-il,int(v1)-iu)
        if pl>pu:
            pl,pu=pu,pl # reverse interval
        if (comp=='<'):
            if pu<v3:
                prev|=D.closed(pl,pu)
            elif pl<v3:
                prev|=D.closed(pl,v3-1)
            if il>=v3:
                prev|=D.closed(il,iu)
            elif iu>=v3:
                prev|=D.closed(v3,iu)
        elif (comp=='>'):
            if pl>int(v3):
                prev|=D.closed(pl,pu)
            elif pu>v3:
                prev|=D.closed(v3+1,pu)
            if iu<=v3:
                prev|=D.closed(il,iu)
            elif il<=v3:
                prev|=D.closed(il,v3)
        else:
            prev|=D.closed(pl,pu)
    acc=prev

print(sum([iv.upper-iv.lower+1 for iv in acc]))
import re
from sympy import Eq, symbols, solve

p_between = re.compile('([A-Z]+) is between ([A-Z]+) and ([A-Z]+)')
p_at = re.compile('([A-Z]+) is at (\d+),(\d+)')
p_from = re.compile('([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)')

instr=open('input.txt', 'r').readlines()

equations=set()
for loc in instr:
    if p_between.match(loc):
        m = p_between.search(loc)
        a,b,c=m.group(1),m.group(2),m.group(3)
        equations.add(Eq(symbols(a+"_x"),(symbols(b+"_x")+symbols(c+"_x"))/2))
        equations.add(Eq(symbols(a+"_y"),(symbols(b+"_y")+symbols(c+"_y"))/2))
    elif p_at.match(loc):
        m = p_at.search(loc)
        a,x,y=m.group(1),int(m.group(2)),int(m.group(3))
        equations.add(Eq(symbols(a+"_x"),x))
        equations.add(Eq(symbols(a+"_y"),y))
    elif p_from.match(loc):
        m = p_from.search(loc)
        a,x,y,b=m.group(1),int(m.group(2)),int(m.group(3)),m.group(4)
        equations.add(Eq(symbols(a+"_x"),symbols(b+"_x")+x))
        equations.add(Eq(symbols(a+"_y"),symbols(b+"_y")+y))

s = solve(equations)
print(s[symbols("X_x")]+","+s[symbols("X_y")])
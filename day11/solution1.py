import re
pat = re.compile('acc = ([-ac\d]+) [\+-] ([-ac\d]+)( if acc )?([\<\>])?( )?([-\d]+)?')
acc=2026
for instr in open('input.txt', 'r').readlines():
    m = pat.search(instr)
    if (m.group(4)=='<' and acc>=int(m.group(6))) or (m.group(4)=='>' and acc<=int(m.group(6))):
        continue
    if m.group(1)=='acc':
        acc+=int(m.group(2))
    else:
        acc=int(m.group(1))-acc
print(acc)
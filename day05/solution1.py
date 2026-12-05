import re
from itertools import *

def press_button(val,button):
    if re.match('\[\d]',button):
        a=button[1:len(button)-1]
        if val==0:
            val=int(a)
        else:
            val=int(str(val)+a)
    elif re.match('\[\*\d]',button): 
        val*=int(button[2:len(button)-1])
    elif re.match('\[\/\d]',button): 
        val//=int(button[2:len(button)-1])
    elif re.match('\[\d\-\>\d]',button):
        val=int(str(val).replace(button[1:button.index('-')],button[button.index('>')+1:len(button)-1]))
    elif re.match('\[oct\]',button):
        val=int(oct(val)[2:])
    elif re.match('\[bksp\]',button):
        val//=10
    return val
     
vals=set()
for buttons in product(open('input.txt', 'r').readline().split(' '), repeat=3):
    val=0
    for b in buttons:
        val=press_button(val,b)
    vals.add(val)
print(sum(vals))
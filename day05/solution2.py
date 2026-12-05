import sys, re
sys.setrecursionlimit(10000)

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

def press_next(val,buttons):
    for b in buttons:
        v = press_button(val,b)
        if v<10000 and not v in vals:
            vals.add(v)
            press_next(v,buttons)

buttons=open('input.txt', 'r').readline().split(' ')
press_next(0,buttons)
print(sum(vals))
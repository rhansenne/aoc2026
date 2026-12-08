params=open('input.txt', 'r').readlines()
pw=params[0].split(':')[1].strip()
pw_start=int(params[1].split(':')[1])
pw_length=int(params[2].split(':')[1])

def expand(pw,step):
    return pw+pw[step-1:step+step-1][::-1]

step=1
while len(pw)<(pw_start+pw_length):
    pw=expand(pw,step)
    step+=1
    
print(pw[pw_start-1:pw_start+pw_length-1])
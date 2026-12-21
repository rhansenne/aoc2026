params=open('input.txt', 'r').readlines()
pw=params[0].split(':')[1].strip()
pw_start=int(params[1].split(':')[1])+100000000000000
pw_length=int(params[2].split(':')[1])

#determine the step number at which the password will appear and its offset without actually generating the full string
numsteps=1
length=len(pw)
while True:
    length+=numsteps
    numsteps+=1
    if length>pw_start:
        break
offset=pw_start-(length-numsteps)

#expand the password up until the correct sequence appears (reversed)
def expand(pw,step):
    return pw+pw[step-1:step+step-1][::-1]

step=1
while len(pw)<2*numsteps:
    pw=expand(pw,step)
    step+=1
pos=2*numsteps-offset-pw_length
print(pw[pos-1:pos+pw_length-1][::-1])
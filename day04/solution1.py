tot=0
for barcode in open('input.txt', 'r').readlines():
    for length in range(1,len(barcode)):
        instr=['?']*length
        pos=0
        match=True
        for c in barcode.strip():
            instr_pos=pos%len(instr)
            if c!='?':
                if instr[instr_pos]!='?' and instr[instr_pos]!=c:
                    match=False
                instr[instr_pos]=c
            pos+=1
        if match:
            break
    tot+=length
print(tot)
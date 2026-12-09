board=[list(l.strip()) for l in open('input.txt', 'r').readlines()]
traces={('N','S'):'|',('N','E'):'L',('N','W'):'J',('S','E'):'F',('S','W'):'7',('E','W'):'-'}
   
damaged=len(board)*len(board[0])
while sum(x.count('.') for x in board)<damaged:
    damaged=sum(x.count('.') for x in board)
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j]=='.':
                certain=set() 
                options=set() 
                if i>0:
                    if board[i-1][j] in {'F','7','|'}:
                        certain.add('N')
                    elif board[i-1][j]=='.':
                        options.add('N')
                if i<len(board)-1:
                    if board[i+1][j] in {'L','J','|'}:
                        certain.add('S')
                    elif board[i+1][j]=='.':
                        options.add('S')
                if j<len(board[0])-1:
                    if board[i][j+1] in {'7','J','-'}:
                        certain.add('E')
                    elif board[i][j+1]=='.':
                        options.add('E')
                if j>0:
                    if board[i][j-1] in {'F','L','-'}:
                        certain.add('W')
                    elif board[i][j-1]=='.':
                        options.add('W')
                
                # check where only one viable trace type remains
                if len(certain)==1:
                    c=next(iter(certain))
                    poss=[]
                    for o in options:
                        if (c,o) in traces:
                            poss.append((c,o))
                        elif (o,c) in traces:
                            poss.append((o,c))
                    if(len(poss)==1):
                        certain=poss[0]
                elif len(certain)==0 and len(options)==2:
                    certain=options

                certain=tuple(certain)
                if len(certain)==2:
                    board[i][j]=traces[certain]

ms={'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}   
time=0     
for i in range(len(board)):
    for j in range(len(board[0])):        
        if board[i][j] in ms:
            time+=ms[board[i][j]]*(1+i+j*1000)
print(time)
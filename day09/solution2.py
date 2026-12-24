import copy

board=[list(l.strip()) for l in open('input.txt', 'r').readlines()]
traces={('N','S'):'|',('N','E'):'L',('N','W'):'J',('S','E'):'F',('S','W'):'7',('E','W'):'-'}
final_loop_length = len(board)*len(board[0]) - sum(x.count('#') for x in board)

def get_options(board,i,j):   
    certain=[] 
    options=[] 
    if board[i][j]=='.':
        if i>0:
            if board[i-1][j] in {'F','7','|'}:
                certain.append('N')
            elif board[i-1][j]=='.':
                options.append('N')
        if i<len(board)-1:
            if board[i+1][j] in {'L','J','|'}:
                certain.append('S')
            elif board[i+1][j]=='.':
                options.append('S')
        if j<len(board[0])-1:
            if board[i][j+1] in {'7','J','-'}:
                certain.append('E')
            elif board[i][j+1]=='.':
                options.append('E')
        if j>0:
            if board[i][j-1] in {'F','L','-'}:
                certain.append('W')
            elif board[i][j-1]=='.':
                options.append('W')
    return certain,options

# returns length of loop starting at (i,j) or -1 if no loop
def loop_length(board,i,j):
    prev_i,prev_j=i,j
    visited=set()
    for n in range(final_loop_length):
        visited.add((i,j))
        pi,pj=i,j
        match (board[i][j]):
            case '|':
                if prev_i<i:
                    i+=1
                else:
                    i-=1
            case '-':
                if prev_j<j:
                    j+=1
                else:
                    j-=1
            case 'F':
                if prev_i>i:
                    j+=1
                else:
                    i+=1
            case '7':
                if prev_i>i:
                    j-=1
                else:
                    i+=1                
            case 'L':
                if prev_i<i:
                    j+=1
                else:
                    i-=1     
            case 'J':
                if prev_i<i:
                    j-=1
                else:
                    i-=1  
            case '.':
                return -1
        if (i,j) in visited:
            break
        prev_i,prev_j=pi,pj  
    return n+1
   
def repair(board):
    damaged=len(board)*len(board[0])
    
    # repair what can be determined with certainty
    while sum(x.count('.') for x in board)<damaged:
        damaged=sum(x.count('.') for x in board)
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]=='.':
                    certain,options=get_options(board,i,j)
 
                    # check where only one viable trace type remains
                    if len(certain)==1:
                        c=certain.pop()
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
                        if -1 < loop_length(board,i,j) < final_loop_length:
                            return None

    # if board fully repaired, check if it forms one giant loop
    if sum(x.count('.') for x in board)==0:
        if loop_length(board,0,0) == final_loop_length:
            return board
        else:
            return None
    
    # if not fully repaired, find first position with multiple options and try each recursively
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j]=='.':
                certain,options=get_options(board,i,j)
                if len(certain)==1:
                    c=certain.pop()
                    for o in options:
                        for trace in {(c,o),(o,c)}:
                            if trace in traces:
                                board2=copy.deepcopy(board)
                                board2[i][j]=traces[trace]
                                b = repair(board2)    
                                if b is not None:
                                    return b
                return None                  
                                
board=repair(board)

ms={'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}   
time=0     
for i in range(len(board)):
    for j in range(len(board[0])):        
        if board[i][j] in ms:
            time+=ms[board[i][j]]*(1+i+j*1000)
print(time)
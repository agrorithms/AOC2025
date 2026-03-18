
def countPassZeroes(filename):
    count=0
    dial=50
    with open(filename) as f:
        for line in f:
            turn = int(line[1:-1])
            if line[0]=='L':
                right=False
            else:
                right=True
            
            for i in range(turn):
                if right:
                    dial+=1
                else:
                    dial-=1
                if dial%100==0:
                    count+=1
    return count

def countZeroes(filename):
    dial=50
    countZero=0
    countPassZero=0
    with open(filename) as f:
        for line in f:
            turn=int(line[1:-1])
            if line[0]=='L':
                if dial==0:
                    countPassZero-=1
                turn*=-1
            dial+=turn
            if dial >=100 or dial <0:
                countPassZero+=abs(dial//100)
                #print(line[:-1], countPassZero)
            elif dial==0:
                countPassZero+=1
                #print(line[:-1], countPassZero)
                        
            
            dial%=100
            
            if dial==0:
                countZero+=1
                #countPassZero+=1
                #print(line[:-1])
                
    return countZero, countPassZero

print(countZeroes('input.txt'))
print(countPassZeroes('input.txt'))
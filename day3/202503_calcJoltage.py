
def calcJoltage(filename: str) -> int:
    totalJolt: int =0
    
    with open(filename) as f:
        for line in f:
            max1: str ='0'
            max2: str ='0'
            for i,c in enumerate(line[:-1]):
                if c>max1 and i!=len(line)-2:
                    max1=c
                    max2='0'
                elif max1!='0' and c>max2:
                    max2=c
                    
            totalJolt+=int(max1+max2)
            print(f"{totalJolt=}, {max1=},{max2=}")
    return totalJolt

def calcJoltage2(filename: str ,n: int = 2) -> int:
    totalJolt: int = 0
    
    with open(filename) as f:
        for line in f:
            maxDigits: list[str] = ['0']*n
            minIdx: int =-1
            for i in range(n):
                
                for j,c in enumerate(line[:-n+i]):
                    if j<=minIdx:
                        continue
                    elif c>maxDigits[i]:
                        maxDigits[i]=c
                        minIdx=j

            totalJolt+=int(''.join(maxDigits))
            #print(f"{totalJolt=}, {maxDigits=}")
            
    return totalJolt
            



      

print(calcJoltage2('input.txt',12))

def readfile(filename,part2):
    lines = []
    with open(filename) as f:
        
        for line in f:
            if not part2:
                lines.append(line[:-1].split())
            else:
                lines.append(list(line))
    return lines


def main(filename,part2=False):
    lines = readfile(filename,part2)
    total=0
    
    if not part2:
        for i in range(len(lines[0])):
            curr=int(lines[0][i])
            add=lines[-1][i]=='+'
            for j in range(1,len(lines)-1):
                if add:
                    curr+=int(lines[j][i])
                else:
                    curr*=int(lines[j][i])
            total+=curr
    else:
        curr=0
        add=False
        for i in range(len(lines[0])):
            currstr=lines[0][i]
            if lines[-1][i] in '+*':
                add=lines[-1][i]=='+'
            for j in range(1,len(lines)-1):

                currstr+=lines[j][i]
            #print(f"{currstr=}")
            #print(f"{currstr=}, {curr=}")
  
            
            if currstr.strip()=='':
                total+=curr
                #print(f"{total=}")
                curr=0
                
            elif add:
                curr+=int(currstr)
            else:
                if curr==0:
                    curr=1
                curr*=int(currstr)
             

    return total
        
                    

 
          
print(f"Part1 Test: {main('sample.txt')} ; Part1 Full Input: {main('input.txt')}")
print(f"Part2 Test: {main('sample.txt',True)} ; Part2 Full Input: {main('input.txt',True)}")
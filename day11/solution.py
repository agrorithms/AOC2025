from collections import namedtuple, defaultdict

Point = namedtuple('Point', 'x y')

def readfile(filename):
    outputs = defaultdict(list)
    with open(filename) as f:
        for line in f:
            outputs[line[0:3]] = line[5:-1].split(' ')
    return outputs

def countPaths(outputs,start, end, visited,pathList):
    
    numPaths=0
    #print(start)
    #print(f"{path=}")
    for device in outputs[start]:
        if device in visited:
            #print('already visited', f"{device=}")
            continue

        elif device == end:
            visited[start]=device
            pathList.append(visited)
            #print(path)
            numPaths += 1
            continue
        visited[start]=device
        """if device in memo:
            print(memo, start)
            numPaths+=memo[device]
            continue
        """
        numPaths+=countPaths(outputs,device,end,visited.copy(),pathList)
    #memo[start]=numPaths
    
    return numPaths 
    


def main(filename,part2=False):
    outputs = readfile(filename)
    visited = dict()
    memo = defaultdict(int)
    pathList=[]
    if part2:
        numPaths = countPaths(outputs,'svr','fft', visited, pathList)*countPaths(outputs,'fft','dac', visited, pathList)*countPaths(outputs,'dac','out', visited, pathList)
        numPaths+= countPaths(outputs,'svr','dac', visited,pathList)*countPaths(outputs,'dac','fft', visited, pathList)*countPaths(outputs,'fft','out', visited, pathList)
    else:

        start = 'you'
        end = 'out'
        numPaths = countPaths(outputs, start , end, visited, pathList)
    print(pathList)
    return numPaths
                    

#print(countPaths(readfile('input.txt'),'svr','fft',set()))
          
print(f"Part1 Test: {main('sample.txt')}")
#print(f"Part1 Full Input: {main('input.txt')}")
#print(f"Part2 Test: {main('sample2.txt',True)}")
#print(f"Part2 Full Input: {main('input.txt',True)}")
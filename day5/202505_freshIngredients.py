
def readFile(filename):
    idRanges=[]
    ingredientIds=[]
    flag=True
    with open(filename) as f:
        
        for line in f:
            if line == '\n':
                flag=False
            elif flag:
                idRanges.append(list(map(lambda x: int(x),line[:-1].split('-'))))
                
            else:
                ingredientIds.append(int(line[:-1]))
    return idRanges,ingredientIds


def main(filename,part2=False):
    idRanges,ingredientIds = readFile(filename)
    fresh=0
    #print( idRanges,ingredientIds)
    if not part2:
        for ingredient in ingredientIds:
            for interval in idRanges:
                if ingredient >= interval[0] and ingredient<= interval[1]:
                    fresh+=1
                    break
        
    else:
        idRanges.sort()
        consolidatedRanges=[idRanges[0]]
        pointer=0
        for interval in idRanges:

            if interval[0]<=consolidatedRanges[pointer][1]:
                consolidatedRanges[pointer][1]=max(interval[1],consolidatedRanges[pointer][1])
            else:
                consolidatedRanges.append(interval)
                pointer+=1
        for interval in consolidatedRanges:
            fresh+=(interval[1]-interval[0]+1) # add 1 since ranges are inclusive
    return fresh

    
          
print(f"Part1 Test: {main('sample.txt')} ; Part1 Full Input: {main('input.txt')}")
print(f"Part2 Test: {main('sample.txt',True)} ; Part2 Full Input: {main('input.txt',True)}")
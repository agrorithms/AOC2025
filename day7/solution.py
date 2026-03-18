from collections import defaultdict


def splitLasers(splitters:str,lasers: 'dict[int,int]',part2: bool):
    splits=0
    for col in list(lasers.keys()):
        if splitters[col]=='^':
            lasers[col-1]+=lasers[col]
            lasers[col+1]+=lasers[col]
            if not part2:
                splits+=1
            else:
                splits+=lasers[col]
            del lasers[col]
    return splits


def readfile(filename,part2):
    with open(filename) as f:
        count = 0 if not part2 else 1 #if part 2 start with 1 'timeline'
        lasers = defaultdict(int)
        lasers[f.readline().index('S')]+=1
        for line in f:
            count+=splitLasers(line,lasers,part2)
    return count
            

def main(filename,part2=False):
    return readfile(filename,part2)
    
          
print(f"Part1 Test: {main('sample.txt')} ; Part1 Full Input: {main('input.txt')}")
print(f"Part2 Test: {main('sample.txt',True)} ; Part2 Full Input: {main('input.txt',True)}")
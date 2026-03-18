from collections import namedtuple, defaultdict

Point = namedtuple('Point', 'x y')

def setupDiagram(filename):

    neighborCount=defaultdict(int)
    rollPoints= set()
    
    with open(filename) as f:
        for y,line in enumerate(f):
            for x,c in enumerate(line[:-1]):
                currCoord = Point(x,y)
                if c == '@':
                    rollPoints.add(currCoord)
                    for i in range(y-1,y+2):
                        for j in range(x-1,x+2):
                            neighborCount[Point(j,i)]+=1 #a roll will count as its own neighbor , will need to consider this when checking validity later
    return neighborCount, rollPoints


def removeRoll(coord,neighborCount,rollPoints):
    rollPoints.remove(coord)
    for i in range(coord.y-1,coord.y+2):
        for j in range(coord.x-1,coord.x+2):
                neighborCount[Point(j,i)]-=1 #removing roll from adj points' neighborcounts


def main(filename,repeating=False):
    neighborCount,rollPoints = setupDiagram(filename)
    countValid=0
    removedFlag=True
    while removedFlag:
        removedFlag=False
        for coord in list(rollPoints):
            if neighborCount[coord]<5: #5 instead of 4 because a roll is considered its own neighbor in this dict , but not per requirements
                countValid+=1
                if repeating:
                    removeRoll(coord,neighborCount,rollPoints)
                    removedFlag=True
                    

    return countValid  
          
print(f"Part1 Test: {main('sample.txt')} ; Part1 Full Input: {main('input.txt')}")
print(f"Part2 Test: {main('sample.txt',True)} ; Part2 Full Input: {main('input.txt',True)}")
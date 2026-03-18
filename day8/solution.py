from collections import namedtuple, defaultdict
import heapq, math

Point = namedtuple('Point', 'x y z')

def calcMagnitude(point: Point):
    return ((point.x**2)+(point.y**2)+(point.z**2))**.5

def readfile(filename):
    with open(filename) as f:
        points = []
        for line in f:
            points.append(Point(*map(lambda x: int(x),line[:-1].split(','))))
        return points

def getClosestPairs(points: list, numPairs: int, part2) -> list:
    closestPairs = []
    for i,pointA in enumerate(points):
        for j in range(i+1,len(points)):
            distance = calcMagnitude(Point(pointA.x-points[j].x,pointA.y-points[j].y,pointA.z-points[j].z))
            if not part2:
                if len(closestPairs)>=numPairs:
                    heapq.heappushpop(closestPairs,(-distance,pointA,points[j])) #negative so that we pop out the farthest distances
                else:
                    heapq.heappush(closestPairs,(-distance,pointA,points[j])) #negative so that we pop out the farthest distances
            else:
                heapq.heappush(closestPairs,(distance,pointA,points[j]))
    return closestPairs

def connectNPairs(nClosestPairs: 'list[tuple]'):
    circuits = []
    addedpoints = set()
    for pair in nClosestPairs:
        currpoints=[pair[1],pair[2]]
        if pair[1] in addedpoints and pair[2] in addedpoints:
            target=None
            #print(f'{currpoints=}')
            for i,circuit in enumerate(circuits[:]): # use a copy so i can pop during iteration
                if not target:
                    if pair[1] in circuit and pair[2] in circuit:
                        break
                    elif pair[1] in circuit or pair[2] in circuit:
                        target=circuits[i]
                else:
                    if (pair[1] in circuit) != (pair[2] in circuit):
                        #print(target)
                        target.update(circuit)
                        #print(circuits[i])
                        circuits.pop(i)
                        addedpoints.update(currpoints)
                        break
                
        elif pair[1] in addedpoints:
            for circuit in circuits:
                if pair[1] in circuit:
                    circuit.add(pair[2])
                    addedpoints.add(pair[2])
                    break
        elif pair[2] in addedpoints:
            for circuit in circuits:    
                if pair[2] in circuit:
                        circuit.add(pair[1])
                        addedpoints.add(pair[1])
                        break
        else:
            addedpoints.update(currpoints)
            circuits.append(set(currpoints))
    return circuits

def createSingleCircuit(ClosestPairs: 'list[tuple]',numPoints):
    pair = heapq.heappop(ClosestPairs)
    
    addedpoints = set([pair[1],pair[2]])
    circuits = [addedpoints]

    

    while (len(circuits[0]) <numPoints) or not ClosestPairs:
        pair = heapq.heappop(ClosestPairs)
        
        currpoints=[pair[1],pair[2]]
        if pair[1] in addedpoints and pair[2] in addedpoints:
            target=None
            #print(f'{currpoints=}')
            for i,circuit in enumerate(circuits[:]): # use a copy so i can pop during iteration
                if not target:
                    if pair[1] in circuit and pair[2] in circuit:
                        break
                    elif pair[1] in circuit or pair[2] in circuit:
                        target=circuits[i]
                else:
                    if (pair[1] in circuit) != (pair[2] in circuit):
                        #print(target)
                        target.update(circuit)
                        #print(circuits[i])
                        circuits.pop(i)
                        addedpoints.update(currpoints)
                        break
                
        elif pair[1] in addedpoints:
            for circuit in circuits:
                if pair[1] in circuit:
                    circuit.add(pair[2])
                    addedpoints.add(pair[2])
                    break
        elif pair[2] in addedpoints:
            for circuit in circuits:    
                if pair[2] in circuit:
                        circuit.add(pair[1])
                        addedpoints.add(pair[1])
                        break
        else:
            addedpoints.update(currpoints)
            circuits.append(set(currpoints))
    #print(currpoints)
    return(currpoints[0].x*currpoints[1].x)
    


def main(filename,numPairs: int = 1000,part2=False):
    points = readfile(filename)
    closestPairs = getClosestPairs(points,numPairs, part2)
    if not part2:
        circuits = connectNPairs(closestPairs)
        top3CircuitSizes= heapq.nlargest(3,map(lambda x: len(x), circuits))
        return math.prod(top3CircuitSizes)
    else:
        return createSingleCircuit(closestPairs,len(points))
    

                    

 
          
print(f"Part1 Test: {main('sample.txt',10)} ; Part1 Full Input: {main('input.txt')}")
print(f"Part2 Test: {main('sample.txt',10,True)}")
print(f"Part2 Full Input: {main('input.txt',1000,True)}")
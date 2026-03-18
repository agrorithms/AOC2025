from collections import namedtuple, defaultdict

Point = namedtuple('Point', 'x y')

def readfile(filename):
    points=[]
    with open(filename) as f:
        for line in f:
            points.append(Point(*map(lambda x: int(x),line[:-1].split(','))))
    return points

def lineDoesNotIntersectArea(lineStart,lineEnd,lowX,highX,lowY,highY):
    xEqual = lineStart.x == lineEnd.x
    if xEqual:
        if lineStart.x>= highX or lineStart.x <= lowX:
            return True 
        comparePoint1=lowY
        comparePoint2=highY
        linepoint1=min(lineStart.y,lineEnd.y)
        linepoint2=max(lineEnd.y, lineStart.y)
        
    else:
        if lineStart.y >= highY or lineStart.y <= lowY:
            return True
        comparePoint1=lowX
        comparePoint2=highX
        linepoint1=min(lineStart.x,lineEnd.x)
        linepoint2=max(lineEnd.x,lineStart.x)
    
    if linepoint1 == comparePoint1 or linepoint2 == comparePoint2:
            #print(f"line start = lowval {linepoint1=}, {linepoint2=}, {lowX=},{highX=},{lowY=},{highY=}")
            return False # true if linepoint2 is outside rectangle
    elif linepoint1 == comparePoint2 or linepoint2 == comparePoint1:
            #print(f"line start = highval {linepoint1=}, {linepoint2=}, {lowX=},{highX=},{lowY=},{highY=}")
            return True # true if linepoint2 is outside rectangle
    
    
    #print(f" {linepoint1=}, {linepoint2=}, {lowX=},{highX=},{lowY=},{highY=}")

    return ((linepoint1 < comparePoint1) and (linepoint2 <= comparePoint1)) or ((linepoint1 >= comparePoint2) and (linepoint2 > comparePoint2))

def isBorderPointValidLower(pointPairsForward,pointPairsBackward,checkPoint,xCompare):
    if checkPoint in pointPairsForward:
            if pointPairsForward[checkPoint].x > xCompare:
                return False
                
            elif pointPairsBackward[checkPoint].x > xCompare:
                return False
    return True

def isBorderPointValidUpper(pointPairsForward,pointPairsBackward,checkPoint,xCompare):
    if checkPoint in pointPairsForward:
            if pointPairsForward[checkPoint].x < xCompare:
                return False
                
            elif pointPairsBackward[checkPoint].x < xCompare:
                return False
    return True

def isBorderPointValidUpperY(pointPairsForward,pointPairsBackward,checkPoint,yCompare):
    if checkPoint in pointPairsForward:
            if pointPairsForward[checkPoint].y < yCompare:
                return False
                
            elif pointPairsBackward[checkPoint].y < yCompare:
                return False
    return True

def isBorderPointValidLowerY(pointPairsForward,pointPairsBackward,checkPoint,yCompare):
    if checkPoint in pointPairsForward:
            if pointPairsForward[checkPoint].y > yCompare:
                return False
                
            elif pointPairsBackward[checkPoint].y > yCompare:
                return False
    return True

def checkBorders(pointPairsForward,pointPairsBackward,lowX,highX,lowY,highY):
    for i in range(lowY+1,highY):
        checkPoint=Point(lowX,i)
        checkPoint2= Point(highX,i)
        if not isBorderPointValidLower(pointPairsForward,pointPairsBackward,checkPoint,lowX) or not isBorderPointValidUpper(pointPairsForward,pointPairsBackward,checkPoint2,highX):
            #print(f"invalid border, {checkPoint=} , {checkPoint2=}" )
            return False
    
    for i in range(lowX+1,highX):
        checkPoint=Point(lowY,i)
        checkPoint2= Point(highY,i)
        if not isBorderPointValidLowerY(pointPairsForward,pointPairsBackward,checkPoint,lowY) or not isBorderPointValidUpperY(pointPairsForward,pointPairsBackward,checkPoint2,highY):
            #print(f"invalid border, {checkPoint=} , {checkPoint2=}" )
            return False
        
    #need to check Y borders
    #print("validborder")
    return True
        
def pointInArea(points,lowX,highX,lowY,highY):
    for point in points:
        if point.x > lowX and point.x <highX and point.y >lowY and point.y <highY:
            return False
    return True



def getLargestRectangle(points: list,pointPairsForward,pointPairsBackward,lines,part2: bool):
    maxRectangle = 0
    for i,pointA in enumerate(points):
        
        for j in range(i+1,len(points)):
            
            #checking if any points are directly next to each other
            if abs(pointA.x-points[j].x) ==1:
                print(f"x {pointA=},{points[j]=},{i=},{j=}")
            if abs(pointA.y-points[j].y) ==1:
                print(f"x {pointA=},{points[j]=},{i=},{j=}")
            
            area=abs((pointA.x-points[j].x+1)*(pointA.y-points[j].y+1)) # plus one to each since range is inclusive
            if not part2:
                maxRectangle=max(area,maxRectangle)
            elif area>maxRectangle:
                areaClearOfLine=False
                lowX=min(pointA.x,points[j].x)
                highX=max(pointA.x,points[j].x)
                lowY=min(pointA.y,points[j].y)
                highY=max(pointA.y,points[j].y)

                if not pointInArea(points,lowX,highX,lowY,highY):
                    continue

                if not checkBorders(pointPairsForward,pointPairsBackward,lowX,highX,lowY,highY):
                    continue
                
                    

                
                for lineStart, lineEnd in lines:
                    if lineStart == pointA or lineStart == points[j] or lineEnd == pointA or lineEnd == points[j]:
                        continue
                    #print(f"comparing lines {pointA=}, {points[j]=}, {lineStart=},{lineEnd=}")
                    areaClearOfLine = lineDoesNotIntersectArea(lineStart, lineEnd,lowX,highX,lowY,highY)
                    #print(areaContainsLine)    
                        
                    if not areaClearOfLine:
                        break

                if areaClearOfLine:
                    #print(f"foundmax {pointA=},{points[j]=},{area=}")
                    maxRectangle=area
                

    return maxRectangle

def getPairDicts(points: list):
    pointPairsForward={}
    pointPairsBackward = {}
    for i in range(len(points)):
        pointPairsBackward[points[i]] = points[(i+1)%len(points)]
        pointPairsForward[points[i]] = points[i-1]
    return pointPairsForward,pointPairsBackward

def getLines(points: list):
    lines=[]
    
    for i in range(len(points)):
        
        lines.append((points[i],points[i-1]))
    return lines


def main(filename,part2=False):
    points = readfile(filename)
    pointPairsForward,pointPairsBackward = getPairDicts(points)
    lines=getLines(points)
 

    return getLargestRectangle(points,pointPairsForward,pointPairsBackward,lines,part2)
    # else:
    #    greenTiles = fillTiles(points)
                    

 # 1474444748 too low
 # 2434466717 too high
          
print(f"Part1 Test: {main('sample.txt')}")
print(f"Part1 Full Input: {main('input.txt')}")
print(f"Part2 Test: {main('sample.txt',True)}") 
print(f"Part2 Full Input: {main('input.txt',True)}")
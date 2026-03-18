import math

def sumInvalidIds(filename):
    invalidTotal=0
    
    with open(filename) as f:
        idRanges=f.readline().split(',')
        for idRange in idRanges:
            id1,id2 = idRange.split('-')
            for id in range(int(id1),int(id2)+1):
                if (math.log10(id)//1)%2==1:
                    idStr=str(id)
                    #print(len(idStr)//2)
                    if idStr[:len(idStr)//2]==idStr[len(idStr)//2:]:
                        invalidTotal+=id


    return invalidTotal

def sumInvalidIds2(filename):
    invalidTotal=0
    
    with open(filename) as f:
        idRanges=f.readline().split(',')
        for idRange in idRanges:
            id1,id2 = idRange.split('-')
            for id in range(int(id1),int(id2)+1):
                numDigits=int((math.log10(id)//1)+1)
                #print(numDigits)
                for i in range(1,(numDigits//2)+1):
                    valid=True
                    if numDigits%i==0:
                        idStr=str(id)
                        idPrefix=idStr[:i]
                        for j in range(1,numDigits//i): # # of segments
                            if idStr[i*j:i*(j+1)]!=idPrefix:
                                valid=False
                                break
                        if valid:
                            invalidTotal+=id
                            #print(f"{id=}, {j=}, {i=}, {numDigits=}")
                            break

    return invalidTotal

print(sumInvalidIds2('input.txt'))
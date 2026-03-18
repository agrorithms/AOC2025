from collections import defaultdict



def readfile(filename):
    buttons = defaultdict(list)
    joltage = defaultdict(list)
    with open(filename) as f:
        
        for line in f:
            linebreakdown=line[:-1].replace('{',']').split(']')
            buttons[linebreakdown[0][1:]] = linebreakdown[1][1:-1].split(' ')
            joltage[linebreakdown[0][1:]] = linebreakdown[2][:-1]
        
    return buttons,joltage


def main(filename,part2=False):
    print(readfile(filename))
    buttons, joltage = readfile(filename)
    return len(buttons), len(joltage)
                    

 
          
print(f"Part1 Test: {main('sample.txt')} ; Part1 Full Input: {main('input.txt')}")
#print(f"Part2 Test: {main('sample.txt',True)} ; Part2 Full Input: {main('input.txt',True)}")
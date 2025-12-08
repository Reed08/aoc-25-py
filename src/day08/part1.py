import math

def dist(p1, p2):
    return math.sqrt((int(p1[0]) - int(p2[0])) ** 2 + (int(p1[1]) - int(p2[1])) ** 2 + (int(p1[2]) - int(p2[2])) ** 2)

circuits = []

with open("./sample-input.txt") as f:
    for line in f:
        line = line.strip()
        circuits.append([line.split(",")])

leastDist = dist(circuits[0], circuits[1])
leastIdxs = [0, 1]
for thisC in range(0, len(circuits)):
    for otherC in range(0, len(circuits)):
        if otherC == thisC: continue

        thisDist = dist(circuits[thisC][0], circuits[otherC][0])
        if thisDist < leastDist:
            leastDist = thisDist
            leastIdxs = [thisC, otherC]

print(f"Dist: {leastDist}\nIdxs: {leastIdxs}\n1: {circuits[leastIdxs[0]][0]}\n2: {circuits[leastIdxs[1]][0]}")
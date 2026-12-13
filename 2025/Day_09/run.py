import numpy as np

# read file
with open('input.txt','r') as f:
    allRaw = f.read().strip().split('\n')

# calc all areas (part 1)
coords = np.array([[int(y) for y in x.split(',')] for x in allRaw]).astype('longlong')
area = np.prod(np.abs(np.reshape(coords,(-1,1,2))-np.reshape(coords,(1,-1,2)))+1,axis=2)
print(np.max(area))

# need this for part 2 indexing to work
if not coords[0][0]==coords[-1][0]:
    coords = np.roll(coords,1,axis=0)

# part 2
def isValid(pt,coords):
    # is pt inside coords?
    if np.any(np.all(np.equal(coords,pt),axis=1)):
        return True
    # create vector of points going to nearest border
    extremeVal = np.max(coords) + 1
    # figure out which direction to walk
    nsewDist = (pt[1],extremeVal-pt[1],extremeVal-pt[0],pt[0])
    d = np.argmin(nsewDist)
    finalVals = (0,extremeVal,extremeVal,0) # nsew
    dimModify = (1,1,0,0) # nsew
    # closest edge
    endingPt = np.array((pt[0]*int(dimModify[d]==1)+finalVals[d]*int(dimModify[d]==0), \
        pt[1]*int(dimModify[d]==0)+finalVals[d]*int(dimModify[d]==1))).astype('longlong')
    # vector of point connecting requested point to edge
    checkPts = np.array([np.linspace(pt[0],endingPt[0],nsewDist[d]+1),\
        np.linspace(pt[1],endingPt[1],nsewDist[d]+1)])
    checkPts = np.reshape(checkPts.flatten('F'),(-1,2))
    # check how many of the points cross a line
    crossLine = isOnTheBorder(checkPts,coords,dimModify[d]==0)
    # if there are an odd number of crossings, we are inside the shape
    return (np.sum(crossLine) % 2) == 1

def isOnTheBorder(pt,coords,checkVert):
    # is pt in between a pair of coordinates
    # checkVert should be 0 or 1 numeric
    checkVert = int(bool(checkVert))
    # reshape pt to be Nx1x2
    pt = np.reshape(pt,(-1,1,2))
    # reshape coords to be 1xMx2
    coords = np.reshape(coords,(1,-1,2))
    # check in-line coordinate
    isInLine = np.reshape(pt[:,0,1-checkVert],(-1,1)) \
        == np.reshape(coords[0,1-checkVert::2,1-checkVert],(1,-1))
    # check along-line coordinate
    ptCheck = np.reshape(pt[:,0,0+checkVert],(-1,1))
    coStart = np.reshape(coords[0,range(0-checkVert,np.shape(coords)[1]-checkVert,2),0+checkVert],(1,-1))
    coStop = np.reshape(coords[0,1-checkVert::2,0+checkVert],(1,-1))
    isBetween = np.logical_and(ptCheck >= np.minimum(coStart,coStop), \
        ptCheck <= np.maximum(coStart,coStop))
    # return
    return np.reshape(np.any(np.logical_and(isInLine,isBetween),axis=1),(-1))

# check which combos of points are OK
validSquare = np.ones((len(coords),len(coords)),dtype='bool')
for i in range(len(coords)):
    print(f"Row {i+1} of {len(coords)}")
    for j in range(i,len(coords)):
        # first two corners we know are good
        corner1 = coords[i];
        corner2 = coords[j];
        # other two corners we need to check
        corner3 = np.array([corner1[0],corner2[1]]).astype('longlong')
        corner4 = np.array([corner2[0],corner1[1]]).astype('longlong')
        # check
        if not (isValid(corner3,coords) and isValid(corner4,coords)):
            validSquare[i,j] = False
            validSquare[j,i] = False
print(np.max(area[validSquare]))

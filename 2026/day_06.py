# 2026 day 5
from AOC import read_file
import numpy as np

# load connections
conns = [[[int(y[0]), [int(z) for z in y[1].split(',')]] for y in [x.split('-')]][0] for x in read_file('day_06_inputs.txt')]

# count links each node has
numNodesMax = np.max([max(x[0], max(x[1])) for x in conns])
nodeLinkCount = np.zeros(numNodesMax, dtype=np.int8)
for conn in conns:
    for link in conn[1]:
        nodeLinkCount[conn[0]-1] += 1
        nodeLinkCount[link-1] += 1
numNodes = np.sum(nodeLinkCount > 0)

# helper function to return numbers a number is connected to
def get_conns(node):
    connList = []
    for c in conns:
        if c[0] == node:
            for d in c[1]:
                connList.append(d)
        elif node in c[1]:
            connList.append(c[0])
    return connList

# initialize grid to all 0s
gridLen = int(np.sqrt(numNodes))
grid = np.zeros((gridLen, gridLen), dtype=np.int64)
inGrid = np.zeros(numNodesMax, dtype=bool)

# fill in values along diagonals
for diag in range(gridLen * 2 - 1):
    # get index vectors
    rowIdx = np.array(range(min(diag, gridLen-1), max(diag-gridLen, -1), -1), dtype=np.int64)
    colIdx = np.array(range(max(diag-gridLen+1, 0), min(diag+1, gridLen)), dtype=np.int64)
    # if more than two elements, do the middle ones first
    if (rowIdx.size > 2) and (diag<gridLen):
        rowIdx = np.hstack([rowIdx[1:-1], rowIdx[0], rowIdx[-1]])
        colIdx = np.hstack([colIdx[1:-1], colIdx[0], colIdx[-1]])
    # special case for first two diagonals
    if diag == 0:
        # pick any corner
        grid[0, 0] = np.flatnonzero(nodeLinkCount == 2)[0] + 1
        inGrid[grid[0, 0] - 1] = True
    elif diag == 1:
        # two connections should exist, order doesn't matter
        cornerConns = get_conns(grid[0, 0])
        grid[1, 0] = cornerConns[0]
        grid[0, 1] = cornerConns[1]
        inGrid[grid[1, 0] - 1] = True
        inGrid[grid[0, 1] - 1] = True
    else:
        # place all nodes
        for row, col in zip(rowIdx, colIdx):
            if row == 0:
                connOptions = get_conns(grid[row, col-1])
            elif col == 0:
                connOptions = get_conns(grid[row-1, col])
            else:
                connOptions = np.intersect1d(
                    get_conns(grid[row-1, col]),
                    get_conns(grid[row, col-1]),
                )
            # try each connection, only 1 will work
            for c in connOptions:
                if not inGrid[c-1]:
                    # this is items
                    grid[row, col] = c
                    inGrid[c-1] = True
                    break
print(grid[gridLen//2, gridLen//2])

# part 2
id1 = np.array([47, 30])
id2 = np.array([29, 59])
id3 = np.array([56, 35])

def grid_coords(grid):
    # returns an array of coordinates such at id1 is at coordinate [47, 30]
    curRow, curCol = np.nonzero(grid == 1)
    rowCoords = np.arange(grid.shape[0]) + id1[0] - curRow
    colCoords = np.arange(grid.shape[1]) + id1[1] - curCol
    return rowCoords, colCoords

def get_coord(grid, val):
    rows, cols = grid_coords(grid)
    idxRow, idxCol = np.nonzero(grid == val)
    return np.array([rows[idxRow[0]], cols[idxCol[0]]])

def is_correct(grid):
    # check if all coords are at the right place
    ok2 = np.all(get_coord(grid, 2) == id2)
    ok3 = np.all(get_coord(grid, 3) == id3)
    return ok2 and ok3

# run through all flip/rotate combos
for flip in [False, True]:
    for rotTimes in [0, 1, 2, 3]:
        # create new array
        grid2 = grid.copy()
        if flip:
            grid2 = np.flip(grid2, axis=0)
        grid2 = np.rot90(grid2, k=rotTimes)
        # check if it's correct
        if is_correct(grid2):
            pt2 = get_coord(grid2, 2026)
            print(f"{pt2[0]},{pt2[1]}")

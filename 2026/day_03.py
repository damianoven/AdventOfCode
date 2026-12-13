# 2026 day 2
from AOC import read_file
import numpy as np

# load forest as 0/1s
forest = np.vstack([[y=='#' for y in x] for x in read_file('day_03_inputs.txt')], dtype=np.int8)

# test each square
pt1 = 0
for row in range(forest.shape[0]):
    for col in range(forest.shape[1]):
        for len in range(1, min(forest.shape[0] - row, forest.shape[1] - col)):
            pt1 += (np.sum(forest[
                [row, row+len, row, row+len],
                [col, col, col+len, col+len],
            ]) == 4)
print(pt1)

# pt 2, include loop for 2D step
pt2 = 0
for row in range(forest.shape[0]):
    for col in range(forest.shape[1]):
        edgeDist = np.array([forest.shape[0] - row - 1, forest.shape[1] - col - 1], dtype=np.int64)
        for rowJump in range(1, np.min(edgeDist) + 1):
            for colJump in range(0, min((edgeDist[0] - rowJump)+1, col+1)):
                pt2 += (np.sum(forest[
                    [row, row+rowJump, row+colJump, row+colJump+rowJump],
                    [col, col-colJump, col+rowJump, col+rowJump-colJump],
                ]) == 4)
print(pt2)

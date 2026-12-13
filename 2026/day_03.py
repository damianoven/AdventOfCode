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

# test rings of squares
pt2 = 0
for row in range(forest.shape[0]):
    for col in range(forest.shape[1]):
        for len in range(1, min(forest.shape[0] - row, forest.shape[1] - col)):
            pt2 += np.sum(4 == np.sum(np.stack([
                forest[row, col:col+len],
                forest[row:row+len, col+len],
                forest[row+len, col+len:col:-1],
                forest[row+len:row:-1, col],
            ]), axis=0))
print(pt2)

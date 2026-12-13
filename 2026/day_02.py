# 2026 day 2
from AOC import read_file
import numpy as np

# load instruction
inst = read_file('day_02_inputs.txt')[0]

# cast to numeric array
colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}
inst_pt1 = np.array([colors[x] for x in inst], dtype=np.int8)

# function since we need it in pt2
def calc_distance(inst_num):
    # robot starts on r
    inst_num = np.insert(inst_num, 0, 0)

    # compute the signed distance of each step
    distance_signed = np.diff(inst_num)

    # add a wrap to any negative steps
    return distance_signed + 6 * (distance_signed <= 0)

# part one answer is sum of steps
print(np.sum(calc_distance(inst_pt1)))

# construct a new array, starting at red then going backwards through colors
inst_pt2 = np.hstack([np.full(np.sum(inst_pt1 == x), x, dtype=np.int8) for x in [0, 5, 4, 3, 2, 1]])

# calc distance
print(np.sum(calc_distance(inst_pt2)))

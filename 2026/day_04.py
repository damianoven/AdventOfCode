# 2026 day 4
from AOC import read_file
import numpy as np

colors = {
    "?":np.nan,
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

# load instructions
inst = [np.array([colors[y] for y in x], dtype=np.float32) for x in read_file('day_04_inputs.txt')]

# if part 2, combine into one
if True:
    inst = [np.hstack(inst)]

# helper function to check if a pattern length works
def is_valid(pat, len):
    for idx in range(len):
        check = pat[idx::len]
        if np.all(np.isnan(check)):
            continue
        if np.all(np.nanmax(check)==check[np.logical_not(np.isnan(check))]):
            continue
        return False
    return True

# run through all patterns
total = 0
for pat in inst:
    # choose test lengths
    minLen = max(1, np.unique(pat, equal_nan=True).size - 1*np.any(np.isnan(pat)))
    maxLen = pat.size
    for len in range(minLen, maxLen + 1):
        if is_valid(pat, len):
            total += len
            break
print(total)

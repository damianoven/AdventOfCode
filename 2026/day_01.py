# 2026 day 1
from AOC import read_file
import numpy as np

# load data
numbers = np.array([int(x) for x in read_file('day_01_inputs.txt')], dtype=np.int64)

# find three most commonly occuring numbers
uniNums, count = np.unique(numbers, return_counts=True)
mostCommon = uniNums[np.argsort(count)[-3:]]

# multiply them
print(np.prod(mostCommon))

# part 2 same but least common
leastCommon = uniNums[np.argsort(count)[:3]]
print(np.prod(leastCommon))

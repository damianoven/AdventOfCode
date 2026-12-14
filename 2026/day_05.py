# 2026 day 5
from AOC import read_file
import numpy as np
import sys

# load instructions
inst = [x[1:-1] for x in read_file('day_05_inputs.txt')[0].split(' ')]

def step(screen, action):
    screenOrig = screen
    if len(action) == 1:
        # [A] action
        screen = (10 * screen) + int(action)
    elif action[0] == '*':
        # [*A] action
        screen *= int(action[1])
    elif action[0] == '/':
        # [/A] action
        screen //= int(action[1])
    elif action == 'oct':
        # octal cast
        screen = int(oct(screen)[2:])
    elif action == 'bksp':
        # backspace action
        screen //= 10
    else:
        # [A->B] replacement action
        screen = int(str(screen).replace(action[0], action[3]))
    return screen if screen<=9999 else screenOrig

# tree search all combinations
uniList = []
for a1 in inst:
    result1 = step(0, a1)
    for a2 in inst:
        result2 = step(result1, a2)
        for a3 in inst:
            result3 = step(result2, a3)
            # append to list if we haven't seen this
            if not result3 in uniList:
                uniList.append(result3)
print(np.sum(uniList))

# pt2
# recursive search
def tree_search(node, inst, resultsList):
    # if this node is already in the results assume it's fully searched
    if node in resultsList:
        return resultsList
    # add this node to the results list
    resultsList.append(node)
    # call recursively on each child
    for a1 in inst:
        resultsList = tree_search(step(node, a1), inst, resultsList)
    return resultsList
sys.setrecursionlimit(int(1e4))  # default=1000
print(np.sum(tree_search(0, inst, [])))

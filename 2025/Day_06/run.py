import numpy as np

# read file
with open('input.txt','r') as f:
    allRaw = f.read().split('\n')

# part 1

# all but one line are numbers
nums = np.array([[int(y) for y in x.split()] for x in allRaw[:-1]]).astype('ulonglong')
# last line is operators
ops = allRaw[-1].split()
doAdd = [x=='+' for x in ops]
doMult = [x=='*' for x in ops]
print(nums)
print(sum(np.sum(nums[:,doAdd],axis=0))+sum(np.prod(nums[:,doMult],axis=0)))

# part 2

# transpose characters
textArr = np.array([[y for y in x] for x in allRaw[:-1]]).transpose()
# form numbers
textVec = np.array([''.join(x).strip() for x in textArr])
# go through each numbers
inst = allRaw[-1]
accumTotal = 0
accumGroup = 0
addNew = True
for i in range(len(textVec)):
    # update operation
    if inst[i]=='+':
        addNew = True
    elif inst[i]=='*':
        addNew = False
        # set current value to 1 instead of 0
        accumGroup = 1
    # do accumulation
    if textVec[i]=='':
        # end of group
        accumTotal += accumGroup
        accumGroup = 0
    elif addNew:
        accumGroup += int(textVec[i])
    else:
        accumGroup *= int(textVec[i])
# add final group
print(accumTotal+accumGroup)

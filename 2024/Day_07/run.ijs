NB. load data
filePath =: '~Projects/adventofcode/2024/day_07/data.txt'
dataS =: cutopen toJ 1!:1 (< jpath filePath)
NB. separate results and inputs
splPt =: (':'i.~]) each dataS
]res =: 
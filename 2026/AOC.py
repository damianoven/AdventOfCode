# helper functions for Advent of Code 2026
import os

def read_file(fileName):
    topDir = os.path.dirname(__file__)
    fullPath = os.path.join(topDir, 'inputs', fileName)
    with open(fullPath, 'r') as f:
        allRaw = f.read().strip().split('\n')
    return allRaw

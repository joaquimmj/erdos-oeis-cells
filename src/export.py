#!/usr/bin/env python3
"""Write the support file read by ls.c.   usage: python3 src/export.py PROBLEM n v > sup.txt"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from problems import SUPPORTS

prob, n, v = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
print(n, v)
for s in SUPPORTS[prob](n):
    print(" ".join(map(str, sorted(set(s)))), 0)

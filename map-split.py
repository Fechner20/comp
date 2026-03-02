import sys
import math
import string

# numbers =["2","5", "7"]
# result = map(int,numbers)
# converted=list(result)
# line = sys.stdin.readline().rstrip()
# split_line = line.split()
# a,b = map(int,split_line)

for l in sys.stdin:
    line = l.rstrip()
    a, b = map(int,line.split())
    c = a+b
    d = a * b
    print (c ,d)

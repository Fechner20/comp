import sys
import math
import string
Test_line=sys.stdin.readline().rstrip()

T = int(Test_line)

for i in range(T):
    line=sys.stdin.rstrip()
    a,b = map(int,line)
    c = a+b
    d = a * b
    print (c ,d)
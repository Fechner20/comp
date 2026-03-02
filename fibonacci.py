import sys
import math
import string

fibonacci = [0,1]
testcases= int(sys.stdin.readline().rstrip())
answer = ""
i=2
num=0
for x in range(testcases):
    position=int(sys.stdin.readline().rstrip())
    while i <= position-1:
        num= fibonacci[i-1]+ fibonacci[i-2]
        fibonacci.append(num) 
        i += 1
    answer += f"{position} = {num}\n"
print(answer)


    
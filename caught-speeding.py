import sys
import math
import string
no = 60
mid1 = 61
mid2 = 80
tcase=int(sys.stdin.readline().rstrip())
answer=""
for x in range(tcase):
    line = (sys.stdin.readline().rstrip()).split()
    bday= line[1]
    speed = int(line[0])
    if bday == "true":
       no += 5
       mid1 += 5
       mid2 += 5
    if speed <= no:
        answer += "No ticket\n"
    elif speed >= mid1 and speed <= mid2:
        answer += "Small ticket\n"
    elif speed > mid2:
        answer += "Big ticket\n"
print(answer.rstrip())


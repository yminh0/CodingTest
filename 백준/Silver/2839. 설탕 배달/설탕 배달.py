import sys
input = sys.stdin.readline
n = int(input())
answer = -1
for f in range(n//5,-1,-1):
    rest = n - f*5
    if rest%3==0:
        answer = f + rest//3
        break
print(answer)
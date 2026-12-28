import sys
from itertools import combinations
input = sys.stdin.readline

n=int(input())
m=[list(map(int,input().split())) for _ in range(n)]

def score(team):
    total=0
    for i,j in combinations(team,2):
        total+=m[i][j]+m[j][i]
    return total
    
answer=float('inf')
for others in combinations(range(1,n),n//2-1):
    start=(0,)+others
    link=[i for i in range(n) if i not in start]
    diff=abs(score(start)-score(link))
    answer=min(answer,diff)
    if answer==0: break
print(answer)
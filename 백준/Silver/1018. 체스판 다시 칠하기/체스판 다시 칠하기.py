import sys
input = sys.stdin.readline
n,m = map(int,input().split())
rec = [input().strip() for _ in range(n)]
answer = 64
for x in range(n-7):
    for y in range(m-7):
        cnt=0
        for i in range(x,x+8):
            for j in range(y,y+8):
                if (i+j)%2==0:
                    if rec[i][j]!='W':
                        cnt+=1
                else:
                    if rec[i][j]!='B':
                        cnt+=1
        answer = min(answer,cnt,64-cnt)
print(answer)
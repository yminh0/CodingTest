import sys
input=sys.stdin.readline
n=int(input())
m=[tuple(map(int,input().split())) for _ in range(n)]
m.sort(key=lambda x:(x[1],x[0]))
count=0
end=0
for s,e in m:
    if s>=end:
        end=e
        count+=1
print(count)
n=int(input())
l=list(map(int,input().split()))

u=sorted(set(l))
rank={v:i for i,v in enumerate((u))}

print(*[rank[x] for x in l])
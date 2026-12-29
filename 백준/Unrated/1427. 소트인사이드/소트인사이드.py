d=list(input().strip())
answer=''
while d:
    m=max(d)
    answer+=m
    d.remove(m)
print(answer)
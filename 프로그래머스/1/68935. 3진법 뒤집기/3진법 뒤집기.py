def solution(n):
    s = ''
    while n > 0:
        s += str(n % 3)  
        n //= 3
    answer = 0
    for ch in s:
        answer = answer * 3 + int(ch)
    return answer
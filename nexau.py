def nen (s):
    n = len (s)
    for i in range (1, n + 1):
        if n % i == 0 :
            tmp = s[:i]
            k = n // i
            if k*tmp == s :
                return f'{k}{tmp}'
    return f'1{s}'
            
t = int (input())
for _ in range (t):
    s =input()
    print (nen (s))
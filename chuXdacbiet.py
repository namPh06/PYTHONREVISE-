def tong (n):
    sum = 0 
    for x in n:
        sum +=  int (x)
    return sum 
def tich (n):
    tich = 1
    for x in n :
        tich *= int (x)
    return tich
t  = int (input())
for i in range (t):
    idx = i + 1
    print ( f"Test #{idx}:")
    n,d = map (int , input().split())
    a = [list (map (int , input().split())) for _ in range (n)]
    ans = []
    for i in range (n):
        for j in range (n):
            tmp = str(a[i][j])
            if (tong (tmp) > 0 and tong (tmp) % d == 0) or ( tich (tmp) > 0 and tich (tmp) %d  == 0):
                ans.append((i + 1,j + 1))
    ans.sort()
    cnt = 0 
    for x in ans :
        cnt += 1
        print (f'Vi tri thu {cnt}: {x}')   
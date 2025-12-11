t = int (input())
def cnt (n):
    return n*(n - 1) // 2 
for _ in range (t):
    n = int (input())
    a = list (map (int , input().split()))
    dict = {}
    for x in a :
        if x in dict :
            dict[x] += 1 
        else :
            dict[x] = 1 
    res = cnt(n)
    sum = 0
    for x in a :
        if dict[x] >= 2 :
            sum += cnt (dict[x])
            dict[x] = 0 
    print (res - sum)
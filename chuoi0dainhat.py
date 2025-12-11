t = int ( input())
for _ in range (t) :
    s = input()
    res = 0 
    cnt = 0 
    for x in s :
        if x == '0':
            cnt += 1
        else :
            cnt  = 0 
        res = max (res , cnt) 
    print (res)
        
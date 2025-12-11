t = int (input())
for _ in range (t):
    s = input()
    res = 0
    cnt = [0] * 256  
    for x in s :
        cnt[ord (x)] += 1 
        res = max (res , cnt[ord (x)]) 
    for x in s :
        if cnt[ord(x)] == res :
            print (x) 
            break
    
t = int (input())
for _ in range (t):
    a = list (map (float , input().split()))
    b = list (map (float , input().split())) 
    p =int (input())
    if len (a) != len (b) :
        print ("INVALID")
    else: 
        tong = 0 
        for i in range (len (a)) :
            tong +=  (abs (b[i] - a[i]))**p
        ans = tong ** (1/p)
        print ("%.5f"%ans)
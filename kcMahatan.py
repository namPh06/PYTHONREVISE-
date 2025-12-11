t = int (input())
for _ in range (t):
    a = list (map (float, input().split()))
    b = list (map (float , input().split()))
    if len (a) != len (b) :
        print ("INVALID")
    else :
        tong = 0 
        for i in range (len (a )) :
            tong += (abs (a[i] - b[i]))
        print ("%.5f"%tong)
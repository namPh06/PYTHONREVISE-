from math import * 
t = int (input())
for _ in range (t):
    a = list (map (int , input().split()))
    b = list (map (int , input().split()))
    if len (a)!= len (b):
        print ("INVALID")
    else :
        kc = 0 
        for i in range (len (a )) :
            kc += (a[i] - b[i])**2
        ans1 = sqrt (kc) 
        tich = 0 
        for i in range (len (a )) : 
            tich += (a[i] * b[i])
        print ('%.2f' % ans1 , end = ' ')
        print (tich) 
        
     

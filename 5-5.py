from math import * 
def check (n):
    if n < 2 :
        return False
    for i in range (2, isqrt(n) + 1) :
        if n % i == 0 :
            return False
    return True
def gt (n):
    ans = 1
    for i in range (1, n + 1):
        ans *= i
    return ans 
def uoc (n):
    a = []
    for i in range (1, isqrt(n ) + 1 ):
        if n % i == 0 :
            a.append(str(i))
            if i != n // i :
                a.append(str(n//i))
    return ",".join (sorted(a))
n = int (input())
print (gt(n))
if check (n):
    print ("YES")
else :
    print ("NO")
print (uoc(n))            
        
from decimal import Decimal, getcontext, ROUND_HALF_UP
t= int (input())
for _ in range (t):
    n = input()
    sum1 = 0 
    tich = 1
    for i in range (len(n)) :
        if (i + 1) % 2 != 0 and n[i] != '0':
            tich *= int (n[i])
        else :
            sum1 += int (n[i])
    if sum1 == 0 :
        print ("INVALID")
    else :
        getcontext().prec = len(str(tich)) + 20
        res = Decimal (tich) / Decimal (sum1)
        ans = res.quantize (Decimal ("0.000001") , rounding= ROUND_HALF_UP)
        print (ans)

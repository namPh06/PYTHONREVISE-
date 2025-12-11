def sum_sqare(n):
    sum = 0 
    while n >  0 :
        digit = n % 10 
        sum += digit * digit 
        n //= 10 
    return sum 
def is_happy(n):
    se = set()
    while n != 1:
        if n in se :
            return False
        se.add (n)
        n = sum_sqare (n) 
    return True
n = int (input())
if is_happy (n):
    print ("YES")
else :
    print ("NO")
    
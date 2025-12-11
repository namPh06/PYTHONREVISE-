def check (s):
    for x in s :
        if x not in "01234" :
            return False
    return True
t = int (input())
for _ in range (t):
    n = input()
    if check (n):
        print ("YES")
    else :
        print ("NO") 
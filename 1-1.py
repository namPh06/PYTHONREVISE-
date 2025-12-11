t = int (input())
for _ in range (t):
    n = input()
    tmp = n[(len(n) - 3) :]
    if tmp == "668":
        print ("YES")
    else :
        print ("NO")

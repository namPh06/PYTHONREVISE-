n = int (input())
a = [list (map (int , input().split())) for _ in range (n)]
check1 = True 
check2 = True
tmp = a[0][0]
for i in range (n):
    if a[i][i] != tmp :
        check1 = False
        break
for i in  range (n):
    for j in range (i + 1, n) :
        if a[i][j] != a[j][i]:
            check2 = False
            break
if check1  == True and check2 == True:
    print ("YES")
else :
    print ("NO")
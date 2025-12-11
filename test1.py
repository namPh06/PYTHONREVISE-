n = int (input())
a = [list (map (int ,input().split())) for _ in range (n)]
k = int (input())
tong1 = 0 
tong2 = 0
for i in range (n):
    for j in range (n):
        if i < j :
            tong1 += a[i][j]
        elif i > j :
            tong2 += a[i][j]
ans = abs (tong1 - tong2)
if ans < k :
    print ("YES")
else :
    print ("NO")
print (ans)

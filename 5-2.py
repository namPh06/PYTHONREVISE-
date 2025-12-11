n = int (input())
a = list (map (int , input().split()))
x = int (input())
ans = []
for i in range (n):
    if x == a[i] :
        ans.append(str(i))
if len (ans) == 0:
    print (-1)
else :
    print (", ".join(ans))
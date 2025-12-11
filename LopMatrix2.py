import sys
data = sys.stdin.read().strip().split()
it = iter (data)
t  = int (next (it))
ans = []
for _ in range (t):
    n = int (next (it)) 
    m = int (next (it))
    a = [[int(next (it))for _ in range (m)] for _ in range (n)]
    b = list (zip (*a))
    for i in range (n):
        row = []
        for j in range (n):
            sum = 0
            for k in range (m):
                sum += a[i][k] * b[k][j]
            row.append (str(sum))
        ans.append (" ".join (row))
print ("\n".join (ans))
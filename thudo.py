def solve (d):
    s = set ("AEIOU")
    a = []
    cnt1 = 0 
    cnt2 = 0 
    for x, y in d.items():
        if y[0] in s :
            a.append(x)
        if len (x) > 5 :
            cnt1 += 1
        if len (y) < 6 :
            cnt2 += 1 
    return (a, cnt1, cnt2)
t = int (input())
for _ in range (t):
    s = input().strip()
    d = eval (s)
    print (solve (d))    
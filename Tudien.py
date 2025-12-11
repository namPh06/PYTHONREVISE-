def solve (d):
    a = []
    sum = 0 
    cnt2 = 0
    for x , y in d.items():
        if isinstance (y, int) and y % 2 == 0 :
            a.append(x)
        if isinstance (y, int) :
            sum += y 
        if isinstance (y, str):
            cnt2 += 1
    return (a , sum , cnt2)
t = int (input())
for _ in range (t):
    s = input().strip()
    d = eval (s)
    print (solve (d))
t = int (input())
for _ in range (t):
    n , m = map (int , input().split())
    a = list (map (int , input().split()))
    b = list (map (int , input().split()))
    se1 = set (a)
    se2 = set (b) 
    res1  = se1 & se2
    res2 = se1 | se2
    print ("%.5f" % (len(res1) / len(res2)))
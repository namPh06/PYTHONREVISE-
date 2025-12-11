f1 = open ("FILE.INP" , "r")
f2 = open ("FILE.OUT" , "w") 
data = f1.read().strip().split("\n")
t = int (data[0])
idx = 1 
a = []
for _ in range (t):
    s1 = data[idx].strip().lower().split()
    s2 = data[idx+1].strip().split()
    idx += 2 
    ans = []
    se = set (s1) 
    for x in s2 :
        if x.lower() in s1 :
            ans.append(x) 
    a.append(" ".join(ans))
f2.write ("\n".join (a))
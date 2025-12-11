f1 = open ("CAESAR.INP" , "r")
f2 = open ("CAESAR.OUT" , "w")
data = f1.read().strip().split("\n")
t = int (data[0])
a = []
for i in range (t):
    n = data[i+1]
    s, k = n.split()
    k = int (k)
    ans = ""
    for x in s :
        if x.islower() :
            res = ord ('a')
        else :
            res = ord ('A')
        new_char = chr ((ord(x) - res + k) % 26 + res) 
        ans += new_char
    a.append(ans)
f2.write("\n".join (a))
f2.close()
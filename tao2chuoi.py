f1 = open ("FILE.INP", "r")
f2 = open ("FILE.OUT", "w")
f1 = f1.read().strip().split()
t = int (f1[0])
a = []
for i in range (t) :
    s = f1[i + 1]
    cnt = [0]*256
    tmp1 = ""
    tmp2 = ""
    for x in s :
        cnt[ord(x)] += 1
    for x in s :
        if cnt[ord(x)] != 0:
            if cnt[ord(x)] == 1 :
                tmp1 += x
            else :
                tmp2 += x 
        cnt[ord(x)] = 0
    tmp1 = "".join (sorted(tmp1))
    tmp2 = "".join (sorted(tmp2))
    if tmp1 == "" :
        tmp1 = "NONE"
    if tmp2 == "":
        tmp2 = "NONE"
    a.append(tmp1)
    a.append(tmp2)
f2.write ("\n".join(a))
f2.close()
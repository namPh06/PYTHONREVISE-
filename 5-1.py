def check (s):
    cnt1 , cnt2, cnt3 , cnt4 = 0 , 0 , 0 , 0 
    for x in s :
        if x.islower():
            cnt1 += 1
        elif x.isupper():
            cnt2 += 1
        elif x.isdigit():
            cnt3 += 1
        elif x in "$#@!" :
            cnt4 += 1
    if len (s) < 6 or len (s) > 12 :
        return False
    if cnt1 < 1 or cnt2 < 1 or cnt3 < 1 or cnt4 < 1 :
        return False 
    return True
s = input().strip()
a = []
for x in s.split(","):
    # print (x)
    if check (x):
        a.append(x)
if len (a) == 0 :
    print ("INVALID PASSWORD")
else :
    print (",".join (a))
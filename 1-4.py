def check1 (s):
    if len (s) % 2 != 0:
        return False
    # if (s[0] == s[2]) :
    #     return False
    tmp = s[1]
    for i in range (1, len (s), 2) :
        if s[i] != tmp:
            return False
    return True
def check2(s):
    if len (s) % 2 != 0:
        return False
    if (s[0] == s[2]) :
        return False
    tmp = s[1]
    for i in range (1, len (s), 2) :
        if s[i] != tmp:
            return False
    return True
t = int (input())
for _ in range (t):
    s = input()
    if len (s) < 3 :
        if check1 (s) :
            print ("YES")
        else :
            print ("NO")
    else :
        if check2 (s):
            print ("YES")
        else :
            print ("NO")
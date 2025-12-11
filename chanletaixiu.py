import sys
a = []
for line in sys.stdin:
    for x in line.split():
        a.append(int (x))
for i in range (1, len (a)):
    n = a[i]
    if n % 2 != 0 :
        print (2, end = '')
    else :
        if n % 4 == 0 :
            print (0,end = '')
        else :
            print (1, end= '')
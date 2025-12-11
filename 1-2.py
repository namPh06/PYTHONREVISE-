t = int (input())
for _ in range (t):
    n = int (input())
    sum = 0
    if n % 2 == 0 :
        cnt = 0 
        for i in range (2, n + 1, 2):
            # print (i)
            cnt += 1
            if cnt % 2 != 0 :
                sum += 1 / i 
            else :
                sum -= 1/ i 
    else :
        cnt = 0 
        for i in range (1, n + 1, 2):
            cnt +=  1
            if cnt % 2 != 0 :
                sum += 1/ i 
            else :
                sum -= 1 / i
    print ("%.5f" %sum) 
def bianary_sort (a ,  x):
    l , r  = 0 , len (a) - 1 
    while l <= r :
        mid = (l  + r ) //2  
        if a[mid] == x :
            return mid 
        elif a[mid] < x :
            l = mid + 1 
        else :
            r = mid - 1 
    return -1
n = int (input())
a = list (map (int , input().split()))
a.sort()
x = int (input())
print (bianary_sort (a,x))
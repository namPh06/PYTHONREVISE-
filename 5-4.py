def get_ls (n , m ):
    ls = 0 
    if 1 <= m <= 2 :
        if n < 1e9 :
            ls = 2.5 
        elif 1e9 <= n <= 3e9 :
            ls = 2.7
        else :
            ls = 2.8
    elif 3 <= m <= 6:
        if n < 1e9 :
            ls = 3.9 
        elif 1e9 <= n <= 3e9 :
            ls = 4.1
        else :
            ls = 4.3
    elif 7 <= m <= 12 :
        if n < 1e9 :
            ls = 4.8 
        elif 1e9 <= n <= 3e9 :
            ls = 4.9
        else :
            ls = 5.0
    elif 13 <= m <= 36:
        if n < 1e9 :
            ls = 4.8 
        elif 1e9 <= n <= 3e9 :
            ls = 5.0
        else :
            ls = 5.1
    else :
        if n < 1e9 :
            ls = 4.7
        elif 1e9 <= n <= 3e9 :
            ls = 4.9
        else :
            ls = 5.0
    return ls 
n = int (input())
m = int (input())
ls = get_ls (n ,m )
print ( int (n * ((ls/100) / 12) * m)) 
print (get_ls(n, m))

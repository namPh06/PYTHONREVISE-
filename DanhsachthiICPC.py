class ThiSinh:
    def __init__(self, id , name , ma):
        self.id = f'C{str (id).zfill(3)}'
        self.name = name 
        self.ma = ma
n = int (input())
dict = {}
for i in range (n) :
    name_t = input()
    name_s = input()
    ma = f'T{str(i+1).zfill(2)}'
    dict[ma] = name_t + " " + name_s 
m = int (input())
a = []
for i in range (m):
    name  = input()
    ma_t = input()
    a.append(ThiSinh (i + 1, name , ma_t))
a.sort (key = lambda x  : x.name)
for x in a :
    print (x.id , x.name , dict[x.ma])
        
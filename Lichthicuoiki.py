class LichThi :
    def __init__(self , id , ma , ngay , gio, nhom):
        self.id = f'Ca{str(id).zfill(3)}'
        self.ma  = ma
        self.ngay = ngay
        self.gio = gio
        self.nhom = nhom
def get_ngay (s) :
    d , m  , y = map (str, s.split("/"))
    return (y, m , d)
def get_gio (s):
    h , m = map (int , s.split(":"))
    return h*60 + m 
n , m =map (int , input().split())
a = []
dict = {}
for _ in range (n):
    ma = input()
    name = input()
    dict[ma] = name 
for i in range (m):
    s = input()
    ma, ngay , gio , nhom = s.split()
    a.append (LichThi (i + 1, ma , ngay , gio , nhom))
a.sort (key = lambda x :( get_ngay (x.ngay) , get_gio (x.gio) , x.id) ) 
for x in a:
    print (x.id , x.ma , dict[x.ma] , x.ngay , x.gio , x.nhom)
    
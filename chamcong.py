class NhanVien:
    def __init__(self, ma,  name , h_in , h_out ):
        self.ma = ma
        self.name = name 
        self.h_in = h_in
        self.h_out = h_out
        self.total = self.get_total()
    def get_total(self):
        h1, m1 = map (int , self.h_in.split(":"))
        h2, m2 = map (int , self.h_out.split(":"))
        return (h2*60 + m2) - (h1*60  + m1) - 60
    def __lt__ (self,  other):
        if self.total != other.total :
            return self.total > other.total 
        return self.name < other.name
    def __str__(self):
        gio = self.total // 60 
        if gio >= 8 :
            tt = "DU"
        else :
            tt = "THIEU"
        phut = self.total % 60
        return f'{self.ma} {self.name} {gio} gio {phut} phut {tt}' 
t = int (input())
a = []
for _ in range (t):
    ma = input()
    name = input()
    h_in  = input()
    h_out = input()
    a.append (NhanVien (ma , name , h_in , h_out))
for x in sorted(a):
    print (x)       
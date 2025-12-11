from decimal import Decimal, getcontext
getcontext().prec = 30   

class ThiSinh:
    def __init__(self, name, ngaysinh, mark1, mark2, mark3):
        self.name = name
        self.ngaysinh = ngaysinh
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3
        sum = self.mark1 + self.mark2 + self.mark3
        tmp = min (self.mark1 , self.mark2 , self.mark3)
        self.total = (sum + tmp)

    def __lt__(self, other):
        if abs (self.total - other.total) < 1e-9:
            return self.name < other.name 
        return self.total > other.total 
t = int(input())
a = []
for _ in range(t):
    name = input().strip()
    ns = input().strip()
    m1 = float (input())
    m2 = float (input())
    m3 = float (input())
    a.append(ThiSinh(name, ns, m1, m2, m3))

for x in sorted(a):
    x.total /= 4.0
    x.total = round (x.total *100 + 1e-9) / 100
    print (x.name , x.ngaysinh , "%.2f"%x.total )

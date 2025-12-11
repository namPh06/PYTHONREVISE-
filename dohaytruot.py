class ThiSinh:
    def __init__(self , id , name , mark, dantoc, kv):
        self.id = f'TS{str(id).zfill(2)}'
        self.name = self.chuanhoa(name) 
        self.mark = mark
        self.dantoc = dantoc 
        self.kv = kv
        self.total = self.get_total()
        if self.total >= 22.2 :
            self.tt = "Do"
        else :
            self.tt = "Truot"
    def chuanhoa (self , s):
        ans = ""
        for x in s.split():
            ans += x.title()
            ans += " "
        return ans 
    def get_total(self):
        diemut = 0 
        if self.dantoc == "Kinh":
            diemut += 0
        else :
            diemut += 1.5
        if self.kv == 1:
            diemut += 1.5
        elif self.kv == 2 :
            diemut += 1
        else :
            diemut += 0 
        return self.mark + diemut
    def __lt__ (self , other):
        if self.total != other.total :
            return self.total > other.total 
        return self.id  < other.id  
    def __str__(self):
        return f'{self.id} {self.name}{self.total:.1f} {self.tt}'
t = int (input())
a = []
for i in range (t):
    name  = input().strip()
    mark = float (input())
    dantoc = input().strip()
    kv = int (input())
    a.append (ThiSinh (i +1 , name , mark, dantoc , kv))
a.sort()
for x in a :
    print (x)
            
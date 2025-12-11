class ThiSinh :
    def __init__(self, name , ns , mark1, mark2 , mark3):
        self.name = name 
        self.ns = ns 
        self.mark1 = mark1 
        self.mark2 = mark2 
        self.mark3 = mark3 
        min_mark = min (mark1, mark2 , mark3)
        self.total = ((mark1 + mark2 + mark3 - min_mark) + min_mark*2) / 4.0
    def __lt__ (self, other):
        if abs (self.total - other.total) < 1e-9 :
            return  self.name < other.name 
        return self.total > other.total
t = int (input())
a = []
for _ in range (t):
    a.append (ThiSinh (input().strip(), input().strip() , float (input().strip()), float (input().strip()), float (input().strip())))
a.sort()
for x in a :
    print (x.name , x.ns , f'{(round (x.total * 100 + 1e-9)/ 100 ) :.2f}')

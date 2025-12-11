class Team :
    def __init__(self , name , score , goal , lose):
        self.name = name
        self.score = score
        self.goal = goal 
        self.lose = lose 
        self.hieuso = self.goal - self.lose
    def __lt__ (self,  other):
        if self.score != other.score :
            return self.score > other.score 
        else :
            if self.hieuso != other.hieuso :
                return self.hieuso > other.hieuso 
        return self.score > other.score 
    def __str__(self):
        return f'{self.name} {self.score} {self.hieuso} {self.goal}'
t = int (input())
a = [] 
for _ in range (t):
    name  = input() 
    score , goal , lose = map (int  ,input().split())
    a.append (Team (name , score , goal , lose))
a = sorted(a) 
for x in a :
    print (x)
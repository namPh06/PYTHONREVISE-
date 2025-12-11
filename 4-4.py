class Team :
    def __init__(self, name , score , hieuso ,goal):
        self.name = name
        self.score = score
        self.hieuso = hieuso 
        self.goal = goal 
t = int (input())
a = []
for _ in range (t):
    name = input().strip()
    score , hieuso, goal = map (int ,input().split())
    a.append (Team (name , score , hieuso , goal))
a.sort (key = lambda x : ((-x.score) , (-x.hieuso), (-x.goal)))
for x in a :
    print (x.name , x.score , x.hieuso, x.goal)
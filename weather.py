import json 
with open ("weathers.json" , "r") as f :
    data = json.load (f)["weather"]
weather = {}
for line in data :
    day = line["date"]
    cs = int (line["humidity"])
    if day not in weather :
        weather[day] = [cs] 
    else :
        weather[day].append (cs)
t = int (input())
for _ in range (t):
    day , q = input().split()
    if day not in weather :
        print ("INVALID")
    else :
        arr = weather[day]
        if q == "max":
            print (max (arr))
        elif q == "min":
            print (min (arr))
        elif q == "sum":
            print (sum (arr))
        else :
            tong = sum (arr)
            length = len (arr)
            print (f"{(tong/length):.4f}")
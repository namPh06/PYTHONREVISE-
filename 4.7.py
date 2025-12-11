import csv 
data = {}
with open ("iris.csv", "r") as f :
    reader = csv.DictReader (f) 
    for row in reader :
        specie =  row["species"]
        if specie not in data :
            data[specie] = {
                "sepal_length" : [], 
                "sepal_width" : [] , 
                "petal_length" : [] , 
                "petal_width" : []
            }
        data[specie]["sepal_length"].append (float (row["sepal_length"]))
        data[specie]["sepal_width"].append (float (row["sepal_width"]))
        data[specie]["petal_length"].append (float (row["petal_length"]))        
        data[specie]["petal_width"].append (float (row["petal_width"]))
t=  int (input())
for _ in range (t):
    specie, col , q  = input().split()
    if specie not in data:
        print ("INVALID")
        continue
    if col not in data[specie] :
        print ("INVALID")
        continue
    arr = data[specie][col]
    if q == "min":
        print (min (arr))
    elif q == "max":
        print (max (arr))
    elif q == "avg":
        tong = sum (arr)
        length = len (arr)
        print (f"{(tong/length):.4f}")
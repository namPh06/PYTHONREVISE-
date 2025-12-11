# import json 
# with open ("sales.json" , "r") as f :
#     data = json.load (f) ["sales"]
# t = int (input())
# for _ in range (t):
#     month , name = input().split()
#     sales = []
#     for item in data :
#         if item["month"] == month and item["store"] == name :
#             sales.append (int (item["revenue"])) 
#     if len (sales) == 0 :
#         print ("INVALID")
#     else :
#         sum = 0 
#         for x in sales :
#             sum += x
#         print (sum)
import json 
with open ("grades.json", "r") as f :
    data = json.load (f) ["grades"]
t = int (input())
for _ in range (t):
    name, sub = input().strip().split()
    a = []
    for item in data :
        if item["name"] == name  and item["subject"] == sub:
            a.append(int (item["grade"]))
    if len (a) == 0 :
        print ("INVALID")
    else :
        tong = sum (a) 
        length = len (a)
        print (f"{tong/ length:.2f}")

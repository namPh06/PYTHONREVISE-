import json
with open ("tips.json", "r") as f :
    data = json.load (f)["tips"]
t  = int (input())
for _ in range (t):
    day, size = input().split()
    size = int (size)
    # bills = [float (item["total_bill"]) for item in data if item["day"] == day and int (item["size"]) == size]
    bills = []
    for item in data :
        if item["day"] == day and int (item["size"]) == size:
            bills.append(float (item["total_bill"]))
    if len(bills) == 0:
        print ("INVALID")
    else :
        avg = sum (bills) / len (bills)
        print (f"{avg:.4f}")
import json

# đọc file json
with open("flights.json", "r") as f:
    data = json.load(f)["flights"]

# gom passengers theo từng năm
year_data = {}
for entry in data:
    year = entry["year"]
    passengers = int(entry["passengers"])
    year_data.setdefault(year, []).append(passengers)

# xử lý yêu cầu
t = int(input())
for _ in range(t):
    year, stat = input().split()
    if year not in year_data:
        print("Invalid")
        continue
    arr = year_data[year]
    if stat == "min":
        print(min(arr))
    elif stat == "max":
        print(max(arr))
    elif stat == "sum":
        print(sum(arr))
    elif stat == "avg":
        avg = sum(arr) / len(arr)
        print(f"{avg:.5f}")
    else:
        print("Invalid")

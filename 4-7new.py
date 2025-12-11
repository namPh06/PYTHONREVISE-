import csv
data = {}
with open("penguins.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        species = row.get("species", "").strip()
        island = row.get("island", "").strip()
        try:
            bl = float(row.get("bill_length_mm", "").strip())
            bd = float(row.get("bill_depth_mm", "").strip())
        except:
            continue
        key = (species, island)
        if key not in data:
            data[key] = {
                "bill_length_mm": [],
                "bill_depth_mm": []
            }
        data[key]["bill_length_mm"].append(bl)
        data[key]["bill_depth_mm"].append(bd)

t = int(input())
for _ in range(t):
    species, island = input().split()
    key = (species, island)
    if key not in data:
        print("INVALID")
        continue
    arr_bl = data[key]["bill_length_mm"]
    arr_bd = data[key]["bill_depth_mm"]
    if not arr_bl or not arr_bd:
        print("INVALID")
        continue
    avg_bl = sum(arr_bl) / len(arr_bl)
    avg_bd = sum(arr_bd) / len(arr_bd)   
    print(f"{avg_bl:.4f} {avg_bd:.4f}")

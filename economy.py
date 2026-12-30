import csv

with open('acnh_items.csv', 'r', encoding='utf-8-sig', newline='') as f:
    items = list(csv.DictReader(f))

counts = {}
for item in items:
    category = item['category']
    counts[category] = counts.get(category, 0) + 1

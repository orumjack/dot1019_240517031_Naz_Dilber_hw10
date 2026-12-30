import csv

with open('acnh_items.csv', 'r', encoding='utf-8-sig', newline='') as f:
    items = list(csv.DictReader(f))

counts = {}
for item in items:
    category = item['category']
    counts[category] = counts.get(category, 0) + 1
    
buyable = []
for item in items:
    if item['buy'] not in ('NA', ''):
        buyable.append(item)
expensive = sorted(buyable, key=lambda item: int(item['buy']), reverse=True)[:5]

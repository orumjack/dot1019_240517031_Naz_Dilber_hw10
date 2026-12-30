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

sell_totals = {}
sell_counts = {}
for item in items:
    if item['sell'] not in ('NA', ''):
        category = item['category']
        sell_totals[category] = sell_totals.get(category, 0) + int(item['sell'])
        sell_counts[category] = sell_counts.get(category, 0) + 1
averages = {}
for category in sell_totals:
    averages[category] = sell_totals[category] / sell_counts[category]
ranked_averages = sorted(averages.items(), key=lambda pair: pair[1], reverse=True)

compared = 0
quarter_matches = 0
for item in buyable:
    if item['sell'] not in ('NA', ''):
        buy = int(item['buy'])
        sell = int(item['sell'])
        if buy > 0:
            compared += 1
            if sell == buy // 4:
                quarter_matches += 1 

not_buyable = len(items) - len(buyable)

print('=== ANIMAL CROSSING ECONOMY ===')
print('Total items:', len(items))
print('\n1. Top 5 categories')
for category, count in sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:5]:
    print(f'{category}: {count:,}')
print('\n2. Five most expensive items')
for item in expensive:
    print(f"{item['name']}: {int(item['buy']):,} Bells")
print('\n3. Average sell price by category')
for category, average in ranked_averages:
    print(f'{category}: {average:,.2f} Bells')
if ranked_averages:
    print('Highest:', ranked_averages[0][0])
    print('Lowest:', ranked_averages[-1][0])
print('\n4. Buy and sell rule')
print(f'Sell equals buy // 4 for {quarter_matches:,} of {compared:,} comparable items.')
if compared:
    print(f'Match rate: {quarter_matches / compared:.1%}')
print('A lower sell price discourages buying and immediately reselling items for profit.')
print('\n5. How many items cannot be bought?')
print(f'{not_buyable:,} items')
print('================================')
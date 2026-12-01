from collections import Counter

items = list(map(int, open("../input.txt").read().splitlines()))

counts = Counter(items)

sorted_items = [item for item, count in counts.most_common()]

print(sorted_items[0] * sorted_items[1] * sorted_items[2])
print(sorted_items[-1] * sorted_items[-2] * sorted_items[-3])

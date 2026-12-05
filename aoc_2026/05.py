from collections import deque
from itertools import product


def bfs():
    visited = {0}
    queue = deque([0])
    while queue:
        current_node = queue.popleft()
        for b in buttons:
            next_node = press(current_node, b)
            if next_node in visited:
                continue
            visited.add(next_node)
            queue.append(next_node)
    return visited


def press(curr_value, b_content):
    if b_content.isnumeric():
        new_value = int(str(curr_value) + b_content)
    elif '*' in b_content:
        value = b_content.split('*')[1]
        new_value = curr_value * int(value)
    elif '/' in b_content:
        value = b_content.split('/')[1]
        new_value = curr_value // int(value)
    elif '->' in b_content:
        value_one, value_two = b_content.split('->')
        new_value = int(str(curr_value).replace(value_one, value_two))
    elif b_content == 'oct':
        new_value = int(f"{curr_value:o}")
    elif b_content == 'bksp':
        s = str(curr_value)[:-1]
        new_value = int(s) if s else 0
    else:
        new_value = curr_value

    if len(str(abs(new_value))) > 4:
        return curr_value
    return new_value

inp = open("../input.txt").read().split(' ')
buttons = [b.split('[')[1].split(']')[0] for b in inp]

p1 = set()
for triplet in product(buttons, repeat=3):
    c_val = 0
    for button in triplet:
        c_val = press(c_val, button)
    p1.add(c_val)
print(sum(list(p1)))
print(sum(bfs()))








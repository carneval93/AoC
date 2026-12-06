from collections import deque, defaultdict

def get_neighbours(node):
    return neighbours_dict[node]

def bfs(start_node):
    visited = {start_node}
    queue = deque([(start_node, 0)])
    level = 0
    while queue:
        current_node, level = queue.popleft()
        for next_node in get_neighbours(current_node):
            if next_node in visited:
                continue
            visited.add(next_node)
            queue.append((next_node, level + 1))
    return level



inp = open("../input.txt").read().splitlines()
neighbours_dict = defaultdict(list)
all_nodes = list()
for i in inp:
    key = int(i.split('-')[0])
    all_nodes.append(key)
    val_list = list(map(int,i.split('-')[1].split(',')))
    neighbours_dict[key] += val_list
    for val_node in val_list:
        neighbours_dict[val_node].append(key)

result = []
for k in all_nodes:
    result.append((bfs(k), k))

print(min(result, key=lambda x:x[0])[1])











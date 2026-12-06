from collections import defaultdict


def get_all_8_symmetries(d, max_idx=40):
    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (max_idx - y, x),
        lambda x, y: (max_idx - x, max_idx - y),
        lambda x, y: (y, max_idx - x),
        lambda x, y: (max_idx - x, y),
        lambda x, y: (x, max_idx - y),
        lambda x, y: (y, x),
        lambda x, y: (max_idx - y, max_idx - x),
    ]
    return [{k: fn(x, y) for k, (x, y) in d.items()} for fn in transforms]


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

start = 0
coordinate_system = dict()
for k, v in neighbours_dict.items():
    if len(v) == 2:
        start = k
        coordinate_system[start] = (0,0)
        break

curr_node = start
while True:
    for n_node in neighbours_dict[curr_node]:
        if len(neighbours_dict[n_node]) == 4:
            continue
        if n_node in coordinate_system:
            continue
        coordinate_system[n_node] = (coordinate_system[curr_node][0] + 1, coordinate_system[curr_node][1])
        curr_node = n_node
        break
    if len(neighbours_dict[curr_node]) == 2:
        break

for i in range(40):
    curr_coordinate_system = coordinate_system.copy()
    for k, pos in curr_coordinate_system.items():
        cnt = 0
        for n_node in neighbours_dict[k]:
            if n_node in coordinate_system:
                continue
            coordinate_system[n_node] = (pos[0], pos[1] + 1)


diff_1_2_x = -18
diff_1_2_y = 29

diff_2_3_x = 27
diff_2_3_y = -24

for i in get_all_8_symmetries(coordinate_system, 40):
    curr_diff_1_2_x = i[2][0] - i[1][0]
    curr_diff_1_2_y = i[2][1] - i[1][1]
    curr_diff_2_3_x = i[3][0] - i[2][0]
    curr_diff_2_3_y = i[3][1] - i[2][1]
    if curr_diff_1_2_x == diff_1_2_x and curr_diff_1_2_y == diff_1_2_y and curr_diff_2_3_x == diff_2_3_x and curr_diff_2_3_y == diff_2_3_y:
        offset_x = i[1][0] - 47
        offset_y = i[1][1] - 30

        x_2026 = i[2026][0] - offset_x
        y_2026 = i[2026][1] - offset_y
        print(x_2026, y_2026)
        break













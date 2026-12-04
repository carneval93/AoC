from collections import defaultdict

inp = open("../input.txt").read().splitlines()

current_grid = defaultdict(str)

row_num = 0
for row in inp:
    col_num = 0
    for col in row:
        current_grid[(col_num, row_num)] = col
        col_num += 1
    row_num += 1

p1 = 0
p2 = 0
fix_grid = current_grid.copy()
for ref_pos, val in fix_grid.items():
    if val == '.':
        continue

    for next_pos, next_val in fix_grid.items():
        if ref_pos == next_pos or next_val == '.':
            continue

        height = next_pos[1] - ref_pos[1]
        width = next_pos[0] - ref_pos[0]

        if current_grid[(ref_pos[0] + width - height, ref_pos[1] + width + height)] == '#' \
            and current_grid[(ref_pos[0] - height, ref_pos[1] + width)] == '#':
                if height == 0 or width == 0:
                    p1 += 1
                p2 += 1

print(p1//4)
print(p2//4)
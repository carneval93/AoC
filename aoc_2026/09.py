from collections import defaultdict, deque

def get_neighbours(node):
    ret = []
    for next_x,next_y,direction in [(0,1,'v'), (1,0,'>'), (-1, 0,'<'), (0, -1,'^')]:
        new_pos = (node[0] + next_x, node[1] + next_y)
        if new_pos not in new_grid or new_grid[new_pos] == '#':
            continue
        if direction == '>' and (new_grid[new_pos] == 'L' or new_grid[new_pos] == 'F' or new_grid[new_pos] == '|'):
            continue
        elif direction == '<' and (new_grid[new_pos] == 'J' or new_grid[new_pos] == '7' or new_grid[new_pos] == '|'):
            continue
        elif direction == '^' and (new_grid[new_pos] == 'J' or new_grid[new_pos] == 'L' or new_grid[new_pos] == '-'):
            continue
        elif direction == 'v' and (new_grid[new_pos] == '7' or new_grid[new_pos] == 'F' or new_grid[new_pos] == '-'):
            continue
        ret.append((direction, new_grid[new_pos]))
    return ret

inp = open("../input.txt").read().splitlines()

grid = dict()
row_num = 0
for row in inp:
    col_num = 0
    for col in row:
        grid[(col_num, row_num)] = col
        col_num += 1
    row_num += 1


curr_grid = grid.copy()
while True:
    new_grid = curr_grid.copy()
    for pos, val in curr_grid.items():
        if val == '.':
            dirs = get_neighbours(pos)
            non_empty = list(filter(lambda item: item[1] != '.', dirs))
            all_dir = [item[0] for item in dirs]
            if len(non_empty) == 2:
                concrete_dir = [item[0] for item in non_empty]
                if {'<', 'v'}.issubset(concrete_dir):
                    new_grid[pos] = '7'
                elif {'>','v'}.issubset(concrete_dir):
                    new_grid[pos] = 'F'
                elif {'<','^'}.issubset(concrete_dir):
                    new_grid[pos] = 'J'
                elif {'>','^'}.issubset(concrete_dir):
                    new_grid[pos] = 'L'
                elif {'>','<'}.issubset(concrete_dir):
                    new_grid[pos] = '-'
                elif {'v','^'}.issubset(concrete_dir):
                    new_grid[pos] = '|'
            elif len(all_dir) == 2:
                if {'<', 'v'}.issubset(all_dir):
                    new_grid[pos] = '7'
                elif {'>','v'}.issubset(all_dir):
                    new_grid[pos] = 'F'
                elif {'<','^'}.issubset(all_dir):
                    new_grid[pos] = 'J'
                elif {'>','^'}.issubset(all_dir):
                    new_grid[pos] = 'L'
                elif {'>','<'}.issubset(all_dir):
                    new_grid[pos] = '-'
                elif {'v','^'}.issubset(all_dir):
                    new_grid[pos] = '|'


    if new_grid == curr_grid:
        break
    curr_grid = new_grid.copy()


rows = range(min(r for _ , r in new_grid), max(r for _,r in new_grid) + 1)
cols = range(min(c for c, _  in new_grid), max(c for c,_ in new_grid) + 1)

for r in rows:
    print(" ".join(new_grid[(c, r)] or " " for c in cols))

result = 0
for (x,y), val in curr_grid.items():
    if val == '.' or val == '#':
        continue
    multiplier = 0
    if val == '|':
        multiplier = 2
    elif val == '-':
        multiplier = 3
    elif val == 'F':
        multiplier = 5
    elif val == '7':
        multiplier = 7
    elif val == 'L':
        multiplier = 11
    elif val == 'J':
        multiplier = 13
    result += multiplier * (1 + y + 1000*x)
print(result)






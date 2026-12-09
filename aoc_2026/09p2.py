import sys

sys.setrecursionlimit(100_000)

def get_next_node_from_edge(c_grid, c_node, c_dir):
  if c_grid[c_node] == 'L':
    if c_dir == 'v':
      return (c_node[0] + 1, c_node[1]), '>'
    elif c_dir == '<':
      return (c_node[0], c_node[1] - 1), '^'
  elif c_grid[c_node] == 'J':
    if c_dir == 'v':
      return (c_node[0] - 1, c_node[1]), '<'
    elif c_dir == '>':
      return (c_node[0], c_node[1] - 1), '^'
  elif c_grid[c_node] == '7':
    if c_dir == '>':
      return (c_node[0], c_node[1] + 1), 'v'
    elif c_dir == '^':
      return (c_node[0] - 1, c_node[1]), '<'
  elif c_grid[c_node] == 'F':
    if c_dir == '<':
      return (c_node[0], c_node[1] + 1), 'v'
    elif c_dir == '^':
      return (c_node[0] + 1, c_node[1]), '>'
  elif c_grid[c_node] == '-':
    if c_dir == '<':
      return (c_node[0] - 1, c_node[1]), '<'
    elif c_dir == '>':
      return (c_node[0] + 1, c_node[1]), '>'
  elif c_grid[c_node] == '|':
    if c_dir == '^':
      return (c_node[0], c_node[1] - 1), '^'
    elif c_dir == 'v':
      return (c_node[0], c_node[1] + 1), 'v'
  return None

def get_neighbours(node, c_grid):
  ret = []
  for next_x, next_y, direction in [
      (0, 1, 'v'),
      (1, 0, '>'),
      (-1, 0, '<'),
      (0, -1, '^'),
  ]:
    new_pos = (node[0] + next_x, node[1] + next_y)
    if new_pos not in c_grid or c_grid[new_pos] == '#':
      continue
    if direction == '>' and (
        c_grid[new_pos] == 'L'
        or c_grid[new_pos] == 'F'
        or c_grid[new_pos] == '|'
    ):
      continue
    elif direction == '<' and (
        c_grid[new_pos] == 'J'
        or c_grid[new_pos] == '7'
        or c_grid[new_pos] == '|'
    ):
      continue
    elif direction == '^' and (
        c_grid[new_pos] == 'J'
        or c_grid[new_pos] == 'L'
        or c_grid[new_pos] == '-'
    ):
      continue
    elif direction == 'v' and (
        c_grid[new_pos] == '7'
        or c_grid[new_pos] == 'F'
        or c_grid[new_pos] == '-'
    ):
      continue
    ret.append((direction, c_grid[new_pos]))
  return ret

REQUIRED_DIRS = {
    '|': {'^', 'v'},
    '-': {'<', '>'},
    'F': {'>', 'v'},
    '7': {'<', 'v'},
    'L': {'>', '^'},
    'J': {'<', '^'},
}

DIRS_TO_TILE = {
    frozenset({'<', 'v'}): '7',
    frozenset({'>', 'v'}): 'F',
    frozenset({'<', '^'}): 'J',
    frozenset({'>', '^'}): 'L',
    frozenset({'>', '<'}): '-',
    frozenset({'v', '^'}): '|',
}

def propagate_and_validate(start_grid):
  curr_grid = start_grid.copy()
  while True:
    new_grid = curr_grid.copy()
    for pos, val in curr_grid.items():
      if val == '#':
        continue

      dirs = get_neighbours(pos, new_grid)
      all_dir = {item[0] for item in dirs}

      if val == '.':
        non_empty = [item for item in dirs if item[1] != '.']
        if len(all_dir) < 2 or len(non_empty) > 2:
          return None

        if len(non_empty) == 2:
          concrete_dir = frozenset(item[0] for item in non_empty)
          new_grid[pos] = DIRS_TO_TILE[concrete_dir]
        elif len(all_dir) == 2:
          new_grid[pos] = DIRS_TO_TILE[frozenset(all_dir)]
      else:
        if not REQUIRED_DIRS[val].issubset(all_dir):
          return None

    if new_grid == curr_grid:
      break
    curr_grid = new_grid

  return curr_grid

def has_premature_loop(c_grid, total):
  visited_global = set()
  start_dir_map = {'|': '^', '-': '>', 'F': '^', '7': '^', 'L': 'v', 'J': 'v'}

  for pos, val in c_grid.items():
    if val in ['.', '#'] or pos in visited_global:
      continue

    curr = pos
    direction = start_dir_map[val]
    loop_nodes = set()

    while curr in c_grid and c_grid[curr] not in ['.', '#']:
      if curr in loop_nodes:
        if curr == pos and len(loop_nodes) < total:
          return True
        break
      loop_nodes.add(curr)
      visited_global.add(curr)
      step = get_next_node_from_edge(c_grid, curr, direction)
      if step is None:
        break
      curr, direction = step

  return False

def solve(c_grid, total):
  c_grid = propagate_and_validate(c_grid)
  if c_grid is None:
    return None

  if has_premature_loop(c_grid, total):
    return None

  open_cells = [pos for pos, val in c_grid.items() if val == '.']
  if not open_cells:
    return c_grid

  best_pos = None
  best_options = None
  best_score = -1

  for pos in open_cells:
    dirs = get_neighbours(pos, c_grid)
    all_dir = {item[0] for item in dirs}
    concrete_dir = {item[0] for item in dirs if item[1] != '.'}

    options = [
        tile
        for req, tile in DIRS_TO_TILE.items()
        if req.issubset(all_dir) and concrete_dir.issubset(req)
    ]
    if not options:
      return None

    score = len(concrete_dir) * 10 - len(options)
    if score > best_score:
      best_score = score
      best_pos = pos
      best_options = options

  for candidate in best_options:
    next_grid = c_grid.copy()
    next_grid[best_pos] = candidate
    res = solve(next_grid, total)
    if res is not None:
      return res

  return None

inp = open('../input.txt').read().splitlines()

grid = dict()
row_num = 0
for row in inp:
  col_num = 0
  for col in row:
    grid[(col_num, row_num)] = col
    col_num += 1
  row_num += 1

total_nodes = sum(1 for v in grid.values() if v != '#')
curr_grid = solve(grid, total_nodes)

rows = range(min(r for _, r in curr_grid), max(r for _, r in curr_grid) + 1)
cols = range(min(c for c, _ in curr_grid), max(c for c, _ in curr_grid) + 1)

for r in rows:
  print(' '.join(curr_grid[(c, r)] or ' ' for c in cols))

result = 0
for (x, y), val in curr_grid.items():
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
  result += multiplier * (1 + y + 1000 * x)
print(result)

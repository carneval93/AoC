from collections import defaultdict
from itertools import combinations

from collections import deque


def make_key(curr_floors):
    gen_floor = {}
    chip_floor = {}
    for floor, data in curr_floors.items():
        for name in data['generators']:
            gen_floor[name] = floor
        for name in data['chips']:
            chip_floor[name] = floor
    return tuple(sorted((gen_floor[name], chip_floor[name]) for name in gen_floor))


def partial_copy(c_floors, *floors_to_copy):
    after = defaultdict(lambda: defaultdict(set))
    for floor, data in c_floors.items():
        after[floor] = {'generators': set(data['generators']), 'chips': set(data['chips'])} if floor in floors_to_copy else data
    return after


def get_neighbours(c_elevator, c_floors):
    neighbours = []
    c_generators = c_floors[c_elevator]['generators']
    c_chips = c_floors[c_elevator]['chips']
    if c_elevator > 1:
        after = partial_copy(c_floors, c_elevator, c_elevator - 1)
        for N in range(1, 3):
            for c in combinations(c_chips, N):
                for c_elem in c:
                    after[c_elevator]['chips'] -= {c_elem}
                    after[c_elevator - 1]['chips'] |= {c_elem}
                neighbours.append((c_elevator - 1, after, 1))
                after = partial_copy(c_floors, c_elevator, c_elevator - 1)
        for N in range(1, 3):
            for c in combinations(c_generators, N):
                for c_elem in c:
                    after[c_elevator]['generators'] -= {c_elem}
                    after[c_elevator - 1]['generators'] |= {c_elem}
                neighbours.append((c_elevator - 1, after, 1))
                after = partial_copy(c_floors, c_elevator, c_elevator - 1)
        for N in list(c_generators.intersection(c_chips)):
            after[c_elevator]['generators'] -= {N}
            after[c_elevator - 1]['generators'] |= {N}
            after[c_elevator]['chips'] -= {N}
            after[c_elevator - 1]['chips'] |= {N}
            neighbours.append((c_elevator - 1, after, 2))
            after = partial_copy(c_floors, c_elevator, c_elevator - 1)
    if c_elevator < 4:
        after = partial_copy(c_floors, c_elevator, c_elevator + 1)
        for N in range(1, 3):
            for c in combinations(c_chips, N):
                for c_elem in c:
                    after[c_elevator]['chips'] -= {c_elem}
                    after[c_elevator + 1]['chips'] |= {c_elem}
                neighbours.append((c_elevator + 1, after, 1))
                after = partial_copy(c_floors, c_elevator, c_elevator + 1)
        for N in range(1, 3):
            for c in combinations(c_generators, N):
                for c_elem in c:
                    after[c_elevator]['generators'] -= {c_elem}
                    after[c_elevator + 1]['generators'] |= {c_elem}
                neighbours.append((c_elevator + 1, after, 1))
                after = partial_copy(c_floors, c_elevator, c_elevator + 1)
        for N in list(c_generators.intersection(c_chips)):
            after[c_elevator]['generators'] -= {N}
            after[c_elevator + 1]['generators'] |= {N}
            after[c_elevator]['chips'] -= {N}
            after[c_elevator + 1]['chips'] |= {N}
            neighbours.append((c_elevator + 1, after, 2))
            after = partial_copy(c_floors, c_elevator, c_elevator + 1)
    return neighbours


def bfs(start_node):
    visited = {(1, make_key(start_node))}
    queue = deque([(1, start_node, 1)])

    states_processed = 0

    while queue:
        current_elevator, current_floors, curr_count = queue.popleft()
        states_processed += 1
        for n_elevator, n_floors, _ in get_neighbours(current_elevator, current_floors):
            if n_elevator == 4 and set(n_floors[4]['generators']) == all_generators and set(
                    n_floors[4]['chips']) == all_chips:
                return curr_count
            n_key = (n_elevator, make_key(n_floors))
            if n_key not in visited and not check_violation(n_elevator, n_floors):
                visited.add(n_key)
                queue.append((n_elevator, n_floors, curr_count + 1))

    return states_processed


def check_violation(new_elevator, new_floors):
    c_floor_dict = new_floors[new_elevator]
    if not c_floor_dict['generators']:
        return False
    for chip in c_floor_dict['chips']:
        if chip not in c_floor_dict['generators']:
            return True
    return False


inp = open("../input.txt").read().splitlines()
step_list = []
all_generators = set()
all_chips = set()
curr_floors = defaultdict(lambda: defaultdict(set))
curr_elevator = 1
line_nr = 1
for line in inp:
    if 'nothing' in line:
        continue
    generators = set()
    chips = set()
    if 'generator' in line:
        for g in line.split(' generator')[:-1]:
            generators.add(g.split(' ')[-1])
            all_generators.add(g.split(' ')[-1])
    if 'microchip' in line:
        for g in line.split(' microchip')[:-1]:
            chips.add(g.split(' ')[-1].replace('-compatible', ''))
            all_chips.add(g.split(' ')[-1].replace('-compatible', ''))
    curr_floors[line_nr] = {'generators': generators, 'chips': chips}
    line_nr += 1


print(bfs(curr_floors))
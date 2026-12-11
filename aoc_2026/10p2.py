from collections import deque
from heapq import heappop, heappush

def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_neighbours_p2(node):
    neighbours = []
    for next_pos_offset_x, next_pos_offset_y in [(1,0), (0,-1), (-1,0), (0,1)]:
        node_neighbours = []
        for n in node:
            x = n[0]
            y = n[1]
            node_neighbours.append((x + next_pos_offset_x, y + next_pos_offset_y))
        neighbours.append(node_neighbours)
    return neighbours

def get_neighbours(node):
    x = node[0]
    y = node[1]
    neighbours = []
    for next_pos_offset_x, next_pos_offset_y in [(1,0), (0,-1), (-1,0), (0,1)]:
        neighbours.append(((x + next_pos_offset_x, y + next_pos_offset_y),1))
    return neighbours


def dijkstra(start_node, end_node):
    if start_node == end_node:
        return 0
    visited = {}
    queue = []
    heappush(queue, (start_node, 0))
    while end_node not in visited.keys() and len(queue) > 0:
        queue.sort(key=lambda x: x[1])
        node_to_check, node_cost = heappop(queue)
        for neighbour in get_neighbours(node_to_check):
            if neighbour[0] not in maze or maze[neighbour[0]] == '#':
                continue
            if neighbour[0] in visited.keys() and (neighbour[1] + node_cost) >= visited[neighbour[0]]:
                continue
            visited[neighbour[0]] = (neighbour[1] + node_cost)
            heappush(queue, (neighbour[0], node_cost + neighbour[1]))
    return visited[end_node] if end_node in visited else None


def a_star(start_node, end_node):
    visited = {start_node: 0}

    queue = [(0, start_node, 0)]
    while True:
        _, current_node, current_steps = heappop(queue)
        if current_node == end_node:
            break
        for next_node in get_neighbours_p2(current_node):
            actual_next_node = []
            i = 0
            for n_node in next_node:
                if n_node in maze and maze[n_node] != '#':
                    actual_next_node.append(n_node)
                else:
                    actual_next_node.append(current_node[i])
                i += 1
            next_state = tuple(actual_next_node)
            if current_steps + 1 >= visited.get(next_state, float('inf')):
                continue
            visited[next_state] = current_steps + 1
            h = max(heuristics[p] for p in actual_next_node)
            heappush(queue, (current_steps + 1 + h, next_state, current_steps + 1))
    return current_steps


mazes = open("../input.txt").read().split('\n\n')
curr_grid = {}

result = 1

rnd = 1
for m in mazes:
    rnd += 1
    inp = m.split('\n')
    maze = dict()
    starts = []
    shelters = []

    row_num = 0
    for row in inp:
        col_num = 0
        for col in row:
            maze[(col_num,row_num)] = col
            if col == '@':
                starts.append((col_num, row_num))
            if col == 'S':
                shelters.append((col_num, row_num))
            col_num += 1
        row_num += 1

    heuristics = dict()
    for s in shelters:
        heuristics[s] = 0

    for pos, val in maze.items():
        if val == '#':
            continue
        for s in shelters:
            ret_steps = dijkstra(s, pos)
            if ret_steps:
                heuristics[pos] = ret_steps


    steps = a_star(tuple(starts), tuple(shelters))
    print(steps)
    result *= steps

print(result)



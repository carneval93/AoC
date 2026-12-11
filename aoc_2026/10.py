import heapq

def get_neighbours(node):
    x = node[0]
    y = node[1]
    neighbours = []
    for next_pos_offset_x, next_pos_offset_y in [(1,0), (0,-1), (-1,0), (0,1)]:
        neighbours.append(((x + next_pos_offset_x, y + next_pos_offset_y),1))
    return neighbours

def dijkstra(start_node, end_node):
    visited = {}
    queue = []
    heapq.heappush(queue, (start_node, 0))
    while end_node not in visited.keys() and len(queue) > 0:
        queue.sort(key=lambda x: x[1])
        node_to_check, node_cost = heapq.heappop(queue)
        for neighbour in get_neighbours(node_to_check):
            if neighbour[0] not in maze or maze[neighbour[0]] == '#':
                continue
            if neighbour[0] in visited.keys() and (neighbour[1] + node_cost) >= visited[neighbour[0]]:
                continue
            visited[neighbour[0]] = (neighbour[1] + node_cost)
            heapq.heappush(queue, (neighbour[0], node_cost + neighbour[1]))
    return visited[end_node] if end_node in visited else None


mazes = open("../input.txt").read().split('\n\n')
curr_grid = {}

result = 1

for m in mazes:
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


    maze_result = 0
    for start_node in starts:
        start_steps = []
        for end_node in shelters:
            steps = dijkstra(start_node, end_node)
            if not steps:
                continue
            start_steps.append(steps)
        maze_result += min(start_steps)
    result *= maze_result

print(result)



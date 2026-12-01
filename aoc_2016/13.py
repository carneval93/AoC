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
    return visited[end_node] if end_node in visited else 100


def wall_or_space(x,y):
    temp_nr = x*x + 3*x + 2*x*y + y + y*y
    temp_nr += num
    if "{0:b}".format(temp_nr).count("1") % 2 == 0:
        return '.'
    else:
        return '#'

num = 1364
curr_pos = (1,1)
goal = (31,39)
maze = dict()

for row in range(50):
    for col in range(50):
        maze[(col,row)] = wall_or_space(col,row)


max_locations = set()
for row in range(50):
    for col in range(50):
        steps = dijkstra(curr_pos, (row,col))
        if steps <= 50:
            max_locations.add((row,col))

print(dijkstra(curr_pos, goal))
print(len(max_locations))




from collections import deque

def get_neighbours(node):
    x = node[0]
    y = node[1]
    neighbours = []
    for next_pos_offset_x, next_pos_offset_y in [(1,0), (0,-1), (-1,0), (0,1)]:
        neighbours.append((x + next_pos_offset_x, y + next_pos_offset_y))
    return neighbours


def bfs(start_node, end_node):
    visited = {start_node}
    queue = deque([(start_node, 1)])
    p1 = list()
    p2 = set()
    while queue:
        current_node, current_steps = queue.popleft()
        for next_node in get_neighbours(current_node):
            steps = current_steps
            if next_node == end_node:
                p1.append(steps)
            if next_node not in visited and next_node in maze and maze[next_node] == '.':
                if steps <= 50:
                    p2.add(next_node)
                steps += 1
                visited.add(next_node)
                queue.append((next_node, steps))
    return p1[0], len(p2)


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


print(bfs(curr_pos, goal))




from collections import deque
import hashlib

def get_neighbours(node, c_path):
    x = node[0]
    y = node[1]
    neighbours = []
    door_states = list(get_md5(c_path)[:4])
    for next_pos_offset_x, next_pos_offset_y, next_move in [(0,-1,'U'), (0,1,'D'), (-1,0,'L'), (1,0,'R')]:
        next_state = door_states.pop(0)
        if next_state in {'b', 'c', 'd', 'e', 'f'}:
            neighbours.append(((x + next_pos_offset_x, y + next_pos_offset_y), next_move))
    return neighbours


def flood(start_node, end_node, path):
    queue = deque([(start_node, path)])
    ret = ''
    min_ret = ''
    first = True
    while queue:
        current_node, current_path = queue.popleft()
        for next_node, next_move in get_neighbours(current_node, current_path):
            if next_node[0] in [-1,4] or next_node[1] in [-1,4]:
                continue
            if next_node == end_node:
                ret = (current_path + next_move)[len(input_string):]
                if first:
                    first = False
                    min_ret = ret
            else:
                queue.append((next_node, current_path + next_move))
    return min_ret, len(ret)


def get_md5(text_string):
    return hashlib.md5(text_string.encode("utf-8")).hexdigest()


input_string = 'hhhxzeay'

pos = (0,0)
goal = (3,3)

print(flood(pos, goal, input_string))
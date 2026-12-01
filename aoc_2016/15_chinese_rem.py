inp = open("../input.txt").read().splitlines()

def get_pos(sum_pos, start_pos, time):
    return (time + start_pos) % sum_pos

r_i = []
m_i = []

i = 0
for instr in inp:
    positions = int(instr.split('has ')[1].split(' positions;')[0])
    start_position = int(instr.split(' position ')[1].split('.')[0])
    t = -(start_position + i) % positions
    r_i.append(-(start_position + i))
    m_i.append(positions)
    i += 1

j = 0
for i in range(len(r_i)):
    


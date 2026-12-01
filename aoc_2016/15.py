inp = open("../input.txt").read().splitlines()

def get_pos(sum_pos, start_pos, time):
    return (time + start_pos) % sum_pos

discs_p1 = []
discs_p2 = []
for instr in inp:
    positions = int(instr.split('has ')[1].split(' positions;')[0])
    start_position = int(instr.split(' position ')[1].split('.')[0])
    discs_p1.append((positions, start_position))

discs_p2 = discs_p1.copy()
discs_p2.append((11,0,0))

for d in [discs_p1, discs_p2]:
    t = 0
    pos_set = set()
    while len(pos_set) != 1:
        temp_t = t
        temp_t += 1
        pos_set = set()
        for disc in d:
            pos_set.add(get_pos(disc[0], disc[1], temp_t))
            temp_t += 1
        t += 1

    print(t-1)
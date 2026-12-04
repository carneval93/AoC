def get_cycle_len(inst):
    for cycle in range(1, len(inst)):
        split_string = [inst[i:i + cycle] for i in range(0, len(inst), cycle)]
        valid = True
        for i in range(cycle):
            index_group = set()
            for gr in split_string:
                if i >= len(gr):
                    continue
                index_group.add(gr[i])
            if '?' in index_group:
                index_group.remove('?')
            if len(index_group) > 1:
                valid = False
                break
        if valid:
            return cycle
    return len(inst)

inp = open("../input.txt").read().splitlines()
p1 = 0
instruction = ''
for j in inp:
    p1 += get_cycle_len(j)
    instruction += j
p2 = get_cycle_len(instruction)
print(p1, p2)







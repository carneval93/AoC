def get_value_of(curr_ch):
    curr_lit = neighbours[curr_ch]
    if 'at' in curr_lit:
        return tuple(map(int, curr_lit.split('at ')[1].split(',')))
    elif 'from' in curr_lit:
        from_ch = curr_lit.split('from ')[1]
        from_ch_corrds = get_value_of(from_ch)
        diff = tuple(map(int,curr_lit.split(' from')[0].split(',')))
        return from_ch_corrds[0] + diff[0], from_ch_corrds[1] + diff[1]
    elif 'between' in curr_lit:
        first_ch = curr_lit.split('between ')[1].split(' and')[0]
        first_ch_corrds = get_value_of(first_ch)
        second_ch = curr_lit.split('and ')[1]
        second_ch_corrds = get_value_of(second_ch)
        return (first_ch_corrds[0] + second_ch_corrds[0]) / 2, (first_ch_corrds[1] + second_ch_corrds[1]) / 2
    else:
        return None


inp = open("../input.txt").read().splitlines()

neighbours = dict()

for i in inp:
    ch = i.split(' is')[0]
    lit = i.split('is ')[1]
    neighbours[ch] = lit

print(get_value_of('SHOVEL'))






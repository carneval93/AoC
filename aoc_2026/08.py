from math import ceil, sqrt

def get_password(which_part):
    indices = list()
    for i in range(which_part, which_part + pw_len):
        steps = ceil((sqrt(8 * (i - len(seed)) + 1) - 1) / 2)
        end_pos = len(seed) + (steps * (steps + 1)) // 2
        end_offset = end_pos - i + steps - 1
        indices.append(end_offset)

    curr_index_start = 0
    curr_index_end = 1
    curr_seed = seed
    rnd = 1
    while len(curr_seed) < max(indices) + 1:
        str_to_take = curr_seed[curr_index_start:curr_index_end]
        curr_seed += str_to_take[::-1]
        rnd += 1
        curr_index_start += 1
        curr_index_end = curr_index_start + rnd

    result = ''
    for j in indices:
        result += curr_seed[j]
    return result


seed = 'rhkgtncq'
p1 = 1320
p2 = 1320 + 100000000000000
pw_len = 16

print(get_password(p1))
print(get_password(p2))

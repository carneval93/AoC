def merge(list_to_merge):
    ret = []
    for x, y in sorted(list_to_merge):
        if not ret:
            ret.append((x, y))
        else:
            highest = ret.pop(-1)
            if (x - highest[1]) <= 1:
                ret.append((highest[0], max(y, highest[1])))
            else:
                ret.append((highest[0], highest[1]))
                ret.append((x, y))
    return ret


def is_number(text: str) -> bool:
  try:
    int(text)
    return True
  except ValueError:
    return False

inp = open("../input.txt").read().splitlines()

acc_list = [(2026,2026)]

for inst in inp[::-1]:
    new_acc_list = []
    for acc in acc_list:
        curr_inst = inst
        new_acc = acc
        if '+' in curr_inst:
            first = curr_inst.split('= ')[1].split(' +')[0]
            if 'if' in curr_inst:
                second = curr_inst.split('= ')[1].split('+ ')[1].split(' if')[0]
            else:
                second = curr_inst.split('= ')[1].split('+ ')[1]
            offset = 0
            if is_number(first):
                offset = int(first)
            elif is_number(second):
                offset = int(second)
            new_acc = (new_acc[0] - offset, new_acc[1] - offset)
        else:
            first = curr_inst.split('= ')[1].split(' - ')[0]
            if 'if' in curr_inst:
                second = curr_inst.split('= ')[1].split(' - ')[1].split(' if')[0]
            else:
                second = curr_inst.split('= ')[1].split(' - ')[1]
            offset = 0
            if is_number(first):
                offset = int(first)
            elif is_number(second):
                offset = int(second)
            new_acc = (offset - new_acc[1], offset - new_acc[0])

        if '<' in curr_inst:
            val = int(curr_inst.split('< ')[1])
            curr_inst = curr_inst.split(' if')[0]
            if new_acc[0] < val:
                new_acc_list.append((new_acc[0], min(new_acc[1], val - 1)))
            if acc[1] >= val:
                new_acc_list.append((max(val, acc[0]), acc[1]))
        elif '>' in curr_inst:
            val = int(curr_inst.split('> ')[1])
            curr_inst = curr_inst.split(' if')[0]
            if new_acc[1] > val:
                new_acc_list.append((max(new_acc[0], val + 1), new_acc[1]))
            if acc[0] <= val:
                new_acc_list.append((acc[0], min(val, acc[1])))
        else:
            new_acc_list.append(new_acc)
    acc_list = new_acc_list.copy()
    acc_list = merge(acc_list)

result = 0
for a,b in acc_list:
    result += b-a+1
print(result)




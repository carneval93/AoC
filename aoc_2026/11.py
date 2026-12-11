def is_number(text: str) -> bool:
  try:
    int(text)
    return True
  except ValueError:
    return False

inp = open("../input.txt").read().splitlines()

acc = 2026

for inst in inp:
    curr_inst = inst
    if '<' in curr_inst:
        val = int(curr_inst.split('< ')[1])
        curr_inst = curr_inst.split(' if')[0]
        if acc >= val:
            continue
    elif '>' in curr_inst:
        val = int(curr_inst.split('> ')[1])
        curr_inst = curr_inst.split(' if')[0]
        if acc <= val:
            continue
    if '+' in curr_inst:
        first = curr_inst.split('= ')[1].split(' +')[0]
        second = curr_inst.split('= ')[1].split('+ ')[1]
        if not is_number(first):
            first = acc
        if not is_number(second):
            second = acc
        acc = int(first) + int(second)
    else:
        first = curr_inst.split('= ')[1].split(' - ')[0]
        second = curr_inst.split('= ')[1].split(' - ')[1]
        if not is_number(first):
            first = acc
        if not is_number(second):
            second = acc
        acc = int(first) - int(second)

print(acc)




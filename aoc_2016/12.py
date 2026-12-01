registers = {'a': 0, 'b': 0, 'c': 1, 'd': 0}
indx = 0
stack = open("../input.txt").read().splitlines()

while indx < len(stack):
    instr = stack[indx]
    if 'cpy' in instr:
        x = int(instr.split('cpy ')[1].split(' ')[0] if instr.split('cpy ')[1].split(' ')[0].isnumeric() else registers[instr.split('cpy ')[1].split(' ')[0]])
        registers[instr.split('cpy ')[1].split(' ')[1]] = x
        indx += 1
    elif 'inc' in instr:
        registers[instr.split('inc ')[1]] = registers[instr.split('inc ')[1]] + 1
        indx += 1
    elif 'dec' in instr:
        registers[instr.split('dec ')[1]] = registers[instr.split('dec ')[1]] - 1
        indx += 1
    elif 'jnz' in instr:
        x = int(instr.split('jnz ')[1].split(' ')[0]) if instr.split('jnz ')[1].split(' ')[0].isnumeric() else registers[instr.split('jnz ')[1].split(' ')[0]]
        y = int(instr.split('jnz ')[1].split(' ')[1])
        if x != 0:
            indx += y
        else:
            indx += 1

print(registers['a'])
from collections import deque

instr = list(open("../input.txt").read())

chain_p1 = deque(['r','o','y','g','b','v'])
chain_p2 = deque(['r','o','y','g','b','v'])
p1 = 0
p2 = 0

p2_instr = instr.copy()
for i in instr:
    while True:
        chain_p1.rotate(-1)
        p1 += 1
        if chain_p1[0] == i:
            break
    next_i = ''
    for k in [chain_p2[0]] + list(chain_p2)[::-1]:
        if k in p2_instr:
            p2_instr.remove(k)
            next_i = k
            break
    while True:
        chain_p2.rotate(-1)
        p2 += 1
        if chain_p2[0] == next_i:
            break

print(p1)
print(p2)

from z3 import *


solver = Solver()

inp = open("../input.txt").read().splitlines()

for i in inp:
    ch = i.split(' is')[0]
    lit = i.split('is ')[1]
    X = Real(ch + 'x')
    Y = Real(ch + 'y')
    if 'at' in lit:
        res =  tuple(map(int, lit.split('at ')[1].split(',')))
        solver.add((X == res[0]))
        solver.add((Y == res[1]))
    elif 'from' in lit:
        from_ch = lit.split('from ')[1]
        A = Real(from_ch + 'x')
        B = Real(from_ch + 'y')
        diff = tuple(map(int, lit.split(' from')[0].split(',')))
        solver.add((X == diff[0] + A))
        solver.add((Y == diff[1] + B))
    elif 'between' in lit:
        first_ch = lit.split('between ')[1].split(' and')[0]
        second_ch = lit.split('and ')[1]
        A = Real(first_ch + 'x')
        B = Real(first_ch + 'y')
        C = Real(second_ch + 'x')
        D = Real(second_ch + 'y')
        solver.add((2 * X == A + C))
        solver.add((2 * Y == B + D))

if solver.check() == sat:
    model = solver.model()
    x = model[Real('Xx')]
    y = model[Real('Xy')]
    print(x, y)
else:
    print('unsat')




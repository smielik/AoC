
waypoints_raw = "roygbv"

wp: dict[str, dict[str, int]] = {}

for outer in waypoints_raw:
    for inner in waypoints_raw:
        steps = 1
        start = waypoints_raw.find(outer) - 1
        goal = waypoints_raw.find(inner) - 1
        if goal > start:
            v = goal - start
        else:
            if goal == start:
                v = 6
            else:
                v = 6 - start + goal
        # print(f'{outer} {inner} -> {v}')
        # wp[outer, inner] = v
        wp.setdefault(outer, {})[inner] = v


# print("obbvb")

# s = wp['r']['o']

# print('o')
# print(s)

# s = s + wp['o']['b']

# print('b')
# print(s)


# s = s + wp['b']['b']

# print('b')
# print(s)

# def distance(of, to) -> int:
    

values: dict[int, int] = {}


res = 0
with open("input") as file:
    for line in file:
        program = line.strip()
        # if number in values:
        #     values[number] = values[number] + 1
        # else:
        #     values[number] = 1

print(program)

def calc(line) -> int:
    now = 'r'
    steps = 0
    for ch in line:
        steps += wp[now][ch]
        now = ch
    return steps

def rearrange(line) -> str:
    res = ''
    now = 0
    open: dict[str, int] = {}
    for c in line:
        if c in open:
            open[c] = open[c] + 1
        else:
            open[c] = 1

    for _t in line:
       
        if open[waypoints_raw[now]] > 0:
            next = now
        else:
            for i in range(1, len(waypoints_raw)):
                if waypoints_raw[5 - i] in open and open[waypoints_raw[5 - i]] > 0:
                    next = 5 - i
                    break
        addition = waypoints_raw[next]
        open[addition] -= 1
        res += addition
        # print(f'next {res}')

    return res

# program = 'rybryb'
long = rearrange(program)
print(f'{program} ->{long}')
print(f'{calc(long)}')

sys.exit()

# //rybryb rrbbyy, giving a total distance of 32.

# rybryb could be rearranged into rrbbyy, giving a total distance of 32.

# Here are a few more examples:

# The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.
# The program groovyyoyo could be rearranged for a total distance of 55.
# The program roygbvroygbvroygbv could be rearranged for a total distance of 103.
program = 'vrvbvg'
print(f'{program} {calc(rearrange(program))} : 33')

program = 'groovyyoyo'
print(f'{program} {calc(rearrange(program))} : 55')

program = 'roygbvroygbvroygbv'
print(f'{program} {calc(rearrange(program))} : 103')


count = 0
answer = 1
stand = 'r'
for cmd in program:
    # print(cmd)
    answer = answer * key
    # print("ans")
    # print( cmd)
    
    if count == 3:
        break    

print("fin")

# print(answer)
# print(answer == test)
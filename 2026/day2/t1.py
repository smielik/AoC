from pathlib import Path

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day2'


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

with open(f"{sub_dir}/input") as file:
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

test = 16
print(f'{program} {calc(program)}')


program = 'roygbv'
print(f'{program} {calc(program)} : 11')


program = 'vbgyor'
print(f'{program} {calc(program)} : 30')

program = 'vvvvvv'
print(f'{program} {calc(program)} : 35')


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
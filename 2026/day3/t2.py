from pathlib import Path

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day3'

tree = '#'

rt = (1, 1)
lt = (0, 1)
lb = (-1, 1)

def count(file) -> int:

    area = {}

    squares = 0

    for row, line in enumerate(file):
        for col, ch in enumerate(line):
            if ch == tree:
                area.setdefault(row, set()).add(col)

                for side in range(1, row + 1):
                    for shift in range(side):
                        # rt
                        exists_rt = (col + (shift)) in area.get(row - (side - shift), set())
                        # lt
                        exists_lt = (col - side + 2*shift) in area.get(row - side, set())
                        # lb
                        exists_lb = (col - (side - shift)) in area.get(row - shift, set())

                        if exists_rt and exists_lt and exists_lb:
                            squares += 1
    return squares

start = 0
for i in range(start, 10):
    with open(f'{sub_dir}/t2{i}') as file:
        if i < 5:
            answer = 1
        elif i < 7:
            answer = 6
        elif i == 7:
            answer = 5
        elif i == 9:
            answer = 1
        else:
            answer = 196

        print(f'{i}')
        squares = count(file)
        print(f' {i} squares is {squares}; answer is {answer}')


with open(f'{sub_dir}/input') as file:
    squares = count(file)
    print(f' input squares is {squares}')

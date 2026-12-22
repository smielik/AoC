from pathlib import Path

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day3'

tree = '#'

def count(file) -> int:

    topLeft = {}
    tl_colweise = {}

    squares = 0

    for row, line in enumerate(file):
        for col, ch in enumerate(line):
            if ch == tree:
                topLeft.setdefault(col, set()).add(row)
                tl_colweise.setdefault(row, set()).add(col)

                for lcol in tl_colweise.get(row, set()):
                    if lcol >= col:
                        continue
                    side = col - lcol
                    if row - side >= 0 and lcol in tl_colweise.get(row - side, set()):
                        # print('square', (lcol, row - side), (col, row))
                        if lcol + side in tl_colweise.get(row - side, set()):
                            squares += 1
    return squares


for i in range(1, 11):
    with open(f'{sub_dir}/t{i}') as file:
        if i < 5:
            answer = 1
        elif i < 9:
            answer = 2
        elif i == 9:
            answer = 5
        else:
            answer = 30

        squares = count(file)
        print(f' {i} squares is {squares}; answer is {answer}')


with open(f'{sub_dir}/input') as file:
    squares = count(file)
    print(f' input squares is {squares}')

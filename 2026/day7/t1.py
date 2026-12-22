import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from point import Point, midpoint

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day7'

shovel = 'SHOVEL'

def ins_loc(locations, line):
    # Process location line
    parts = line.split()
    locations[parts[0]] = Point(parts[-1])

def ins_shift(shifts, line):
    # Process shift line
    parts = line.split()
    shifts[parts[0]] = (parts[-1], Point(parts[-3]))

def ins_mid(mids, line):
    # Process raw area line
    parts = line.split()
    mids[parts[0]] = (parts[-1], parts[-3])


def read_input(file):
    locations = {}
    shifts = {}
    mids = {}
    for line in file:
        if " at " in line:
            ins_loc(locations, line)
        elif " from " in line:
            ins_shift(shifts, line)
        elif " between " in line:
            ins_mid(mids, line)
        else:
            print(f"Unknown line: {line}")
    
    return locations, shifts, mids


def find(needle, locations, shifts, mids):
    print(f'->{needle}')
    # Implements the logic to find the needle
    if needle in locations:
        print(f"{needle} loc={locations[needle]}")
        return locations[needle]
    if needle in shifts:
        label = shifts[needle][0]
        loc = find(label, locations, shifts, mids)
        res = loc + shifts[needle][1]
        print(f"{needle} shifted={res}")
        return res
    if needle in mids:
        res =  midpoint(find(mids[needle][0], locations, shifts, mids), find(mids[needle][1], locations, shifts, mids))
        print(f"{needle} mid={res}")
        return res
    else:
        print(f'{needle} is knowere')

input = 'test'
input = 'input'
with open(f'{sub_dir}/{input}') as file:
    locations, shifts, mids = read_input(file)

    has_new = True
    s = find(shovel, locations, shifts, mids)
    print(f'{s}')

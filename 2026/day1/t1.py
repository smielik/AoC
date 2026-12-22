from pathlib import Path

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day1'

values: dict[int, int] = {}

with open(f"{sub_dir}/input") as file:
    numbers = [int(line.strip()) for line in file if line.strip()]
    for line in file:
        number = int(line.strip())
        if number in values:
            values[number] = values[number] + 1
        else:
            values[number] = 1

# print(numbers)

test = 57062816

count = 0
answer = 1
for key, value in sorted(values.items(), key=lambda pair: pair[1], reverse=True):
    count = count + 1
    print(key, value)
    answer = answer * key
    # print("ans")
    # print( answer)
    
    if count == 3:
        break    

print("fin")

print(answer)
print(answer == test)
import re

with open("day5/input", "r") as file:
    text = file.read()

# Recognize buttons such as 9, *11, /7, 1->8, oct, and bksp.
buttons = re.findall(r"\d+->\d+|\*\d+|/\d+|\d+|oct|bksp", text)

reachable = {0}
frontier = {0}

for _ in range(3):
    next_frontier = set()

    for value in frontier:
        for button in buttons:
            if button == "oct":
                result = int(oct(value)[2:])
            elif button == "bksp":
                result = value // 10
            elif "->" in button:
                old, new = button.split("->")
                result = int(str(value).replace(old, new))
            elif button.startswith("*"):
                result = value * int(button[1:])
            elif button.startswith("/"):
                result = value // int(button[1:])
            else:
                # Append the button's digits; from 0, the screen becomes A.
                result = int(str(value) + button) if value != 0 else int(button)

            next_frontier.add(result)

    reachable.update(next_frontier)
    frontier = next_frontier

print(sum(reachable))

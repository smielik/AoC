import re

with open("day5/input", "r") as file:
    text = file.read()

buttons = re.findall(r"\d+->\d+|\*\d+|/\d+|\d+|oct|bksp", text)

def press(value, button):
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
        result = int(str(value) + button) if value != 0 else int(button)

    # An over-limit result means the button has no effect.
    return result if result <= 9999 else value


reachable = {0}
frontier = [0]

while frontier:
    value = frontier.pop()

    for button in buttons:
        result = press(value, button)
        if result not in reachable:
            reachable.add(result)
            frontier.append(result)

print(sum(reachable))

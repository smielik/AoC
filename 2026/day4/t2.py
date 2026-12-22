def minimum_instructions(barcode):
    n = len(barcode)

    for period in range(1, n + 1):
        colors_at_position = [None] * period
        valid = True

        for i, color in enumerate(barcode):
            if color == "?":
                continue

            position = i % period
            if colors_at_position[position] is None:
                colors_at_position[position] = color
            elif colors_at_position[position] != color:
                valid = False
                break

        if valid:
            return period


with open("day4/input", "r") as file:
    barcode = "".join(file.read().split())

print(minimum_instructions(barcode))

from pathlib import Path

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day4'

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


with open(f"{sub_dir}/input", "r") as file:
    barcodes = [line.strip() for line in file if line.strip()]

print(sum(minimum_instructions(barcode) for barcode in barcodes))

class Point:
    def __init__(self, x, y=None):
        if y is None:
            # Handle both "123,456" and "+123,-456" formats
            parts = x.strip().split(",")
            self.x = int(parts[0])
            self.y = int(parts[1])
        else:
            self.x = int(x)
            self.y = int(y)

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other: int):
        return Point(self.x * other, self.y * other)

    def __repr__(self):
        return f"{self.x},{self.y}"

def midpoint(a, b):
    # Use integer division for AoC coordinates
    return Point((a.x + b.x) // 2, (a.y + b.y) // 2)

# class Point:
#     def __init__(self, x, y=None):
#         if y is None:
#             self.x, self.y = map(int, x.strip().split(","))
#         else:
#             self.x = int(x)
#             self.y = int(y)

#     def __add__(self, other):
#         return Point(self.x + other.x, self.y + other.y)

#     def __sub__(self, other):
#         return Point(self.x - other.x, self.y - other.y)

#     def __mul__(self, other: int):
#         return Point(self.x - other, self.y - other)

#     def __repr__(self):
#         return f"Point({self.x}, {self.y})"

# def midpoint(a, b):
#     return Point((a.x + b.x) / 2, (a.y + b.y) / 2)

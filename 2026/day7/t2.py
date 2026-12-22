import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from point import Point

sys.setrecursionlimit(100_000)

sub_dir = Path.cwd() / "2026/day7"
SHOVEL = "SHOVEL"
X = "X"


def read_equations(lines):
    eqs = ([], [])
    for line in lines:
        parts = line.split()
        if not parts:
            continue
        if " at " in line:
            p = Point(parts[-1])
            for axis, v in enumerate((p.x, p.y)):
                eqs[axis].append(({parts[0]: Fraction(1)}, Fraction(v)))
        elif " from " in line:  # T = S + d
            t, s, d = parts[0], parts[-1], Point(parts[-3])
            for axis, v in enumerate((d.x, d.y)):
                eqs[axis].append(({t: Fraction(1), s: Fraction(-1)}, Fraction(v)))
        elif " between " in line:  # 2Z - A - B = 0
            z, a, b = parts[0], parts[-3], parts[-1]
            for axis in (0, 1):
                row = {}
                for var, c in ((z, 2), (a, -1), (b, -1)):
                    row[var] = row.get(var, 0) + c
                eqs[axis].append(({k: Fraction(v) for k, v in row.items() if v}, Fraction(0)))
        else:
            print(f"Unknown line: {line!r}")
    return eqs


class System:

    def __init__(self, equations):
        self.pivots = {}
        self.memo = {}
        for coeffs, rhs in equations:
            self.add(dict(coeffs), rhs)

    def add(self, coeffs, rhs):
        for var in [v for v in coeffs if v in self.pivots]:
            c = coeffs.pop(var, None)
            if c is None:
                continue
            prow, prhs = self.pivots[var]
            rhs -= c * prhs
            for k, pc in prow.items():
                nc = coeffs.get(k, 0) - c * pc
                if nc:
                    coeffs[k] = nc
                else:
                    coeffs.pop(k, None)
        while any(v in self.pivots for v in coeffs):
            return self.add(coeffs, rhs)
        if not coeffs:
            return
        pivot = next(iter(coeffs))
        c = coeffs.pop(pivot)
        self.pivots[pivot] = ({k: v / c for k, v in coeffs.items()}, rhs / c)

    def expr(self, var):
        if var in self.memo:
            return self.memo[var]
        if var not in self.pivots:
            res = ({var: Fraction(1)}, Fraction(0))
        else:
            prow, prhs = self.pivots[var]
            free, const = {}, prhs
            for k, c in prow.items():
                kf, kc = self.expr(k)
                const -= c * kc
                for fv, fc in kf.items():
                    nc = free.get(fv, 0) - c * fc
                    if nc:
                        free[fv] = nc
                    else:
                        free.pop(fv, None)
            res = (free, const)
        self.memo[var] = res
        return res

    def value(self, var):
        free, const = self.expr(var)
        return None if free else const


def fmt(v):
    return str(int(v)) if v.denominator == 1 else str(v)


def main(name="input"):
    with open(sub_dir / name) as file:
        eqs = read_equations(file)
    systems = [System(e) for e in eqs]

    for goal in (SHOVEL, X):
        vals = [s.value(goal) for s in systems]
        if None in vals:
            print(f"{goal}: not determined by the input")
        else:
            print(f"{goal}: {fmt(vals[0])},{fmt(vals[1])}")


if __name__ == "__main__":
    main()

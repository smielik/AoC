from pathlib import Path
import sys
from xmlrpc.client import MAXINT

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day6'

def read_input(file):
    for line in file:
        left, rest = line.split("-", 1)
        first = int(left)
        numbers = set(int(x) for x in rest.split(","))
        rawarea[first] = numbers


input = 't1'
input = 'input' # 397
# input = 't2'
with open(f'{sub_dir}/{input}') as file:
    rawarea = {}
    read_input(file)    

    area = {}    
    # enrich
    for el in rawarea:
        area[el] = rawarea[el]
        for inner in rawarea[el]:
            inn_el_neig = rawarea.get(inner, set())
            inn_el_neig.update(area.get(inner, set()))
            inn_el_neig.add(el)

            area[inner] = inn_el_neig

# Ambiguous coordinates: [(27, 49), (39, 61)]

from collections import deque
from pathlib import Path

ANCHORS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
TARGET = 2026


def read_graph(filename):
    graph = {}

    for line_number, raw in enumerate(Path(filename).read_text().splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if "-" not in line:
            raise ValueError(f"Line {line_number}: expected ID-neighbors")

        node_text, neighbor_text = line.split("-", 1)
        node = int(node_text)
        graph.setdefault(node, set())

        for text in neighbor_text.split(","):
            neighbor = int(text)
            graph[node].add(neighbor)
            graph.setdefault(neighbor, set())
            graph[neighbor].add(node)

    return graph


def bfs_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)

    return distances


def solve(graph):
    nodes = list(graph)

    if TARGET not in graph or any(anchor not in graph for anchor in ANCHORS):
        raise ValueError("Input is missing the target or one of the anchor lights")

    anchor_distances = {
        anchor: bfs_distances(graph, anchor)
        for anchor in ANCHORS
    }

    if any(len(d) != len(graph) for d in anchor_distances.values()):
        raise ValueError("The wire graph is disconnected")

    # Build candidate coordinates for each light from its distances
    # to the three anchors.
    max_distance = max(d[TARGET] for d in anchor_distances.values())
    max_x = max(x for x, _ in ANCHORS.values()) + max_distance
    max_y = max(y for _, y in ANCHORS.values()) + max_distance

    domains = {}
    for node in nodes:
        candidates = set()

        for x in range(max_x + 1):
            for y in range(max_y + 1):
                if all(
                    abs(x - ax) + abs(y - ay) == anchor_distances[a][node]
                    for a, (ax, ay) in ANCHORS.items()
                ):
                    candidates.add((x, y))

        if not candidates:
            raise ValueError(f"No candidate coordinate for light {node}")
        domains[node] = candidates

    # Lock the anchor coordinates.
    for node, coordinate in ANCHORS.items():
        domains[node] = {coordinate}

    # Each wire must join orthogonally adjacent coordinates.
    edges = {
        (a, b)
        for a in graph
        for b in graph[a]
        if a < b
    }

    def adjacent(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1

    solutions = set()
    solution_limit = 2  # Two distinct target answers are enough to prove ambiguity.

    def propagate(current):
        changed = True

        while changed:
            changed = False

            # Different lights cannot occupy the same coordinate.
            fixed = {}
            for node, domain in current.items():
                if len(domain) == 1:
                    coordinate = next(iter(domain))
                    if coordinate in fixed and fixed[coordinate] != node:
                        return False
                    fixed[coordinate] = node

            for node, domain in current.items():
                if len(domain) > 1:
                    reduced = domain - set(fixed)
                    if not reduced:
                        return False
                    if reduced != domain:
                        current[node] = reduced
                        changed = True

            # Every wire must have support at the other end.
            for a, b in edges:
                da, db = current[a], current[b]

                new_a = {
                    p for p in da
                    if any(adjacent(p, q) for q in db)
                }
                if not new_a:
                    return False
                if new_a != da:
                    current[a] = new_a
                    changed = True

                da, db = current[a], current[b]
                new_b = {
                    q for q in db
                    if any(adjacent(p, q) for p in da)
                }
                if not new_b:
                    return False
                if new_b != db:
                    current[b] = new_b
                    changed = True

        return True

    def search(current):
        if len(solutions) >= solution_limit:
            return

        current = {node: set(domain) for node, domain in current.items()}
        if not propagate(current):
            return

        unresolved = [node for node in nodes if len(current[node]) > 1]
        if not unresolved:
            solutions.add(next(iter(current[TARGET])))
            return

        node = min(unresolved, key=lambda n: len(current[n]))
        for coordinate in current[node]:
            branch = {n: set(d) for n, d in current.items()}
            branch[node] = {coordinate}
            search(branch)
            if len(solutions) >= solution_limit:
                return

    search(domains)

    if not solutions:
        raise ValueError(
            "No valid layout found. The input may not describe a complete grid."
        )
    if len(solutions) > 1:
        print("The graph permits multiple layouts for light 2026; examples:")
        for coordinate in sorted(solutions):
            print(coordinate)
    else:
        x, y = next(iter(solutions))
        print(f"Light {TARGET}: {x},{y}")


if __name__ == "__main__":
    solve(read_graph(f'{sub_dir}/{input}'))

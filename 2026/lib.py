from pathlib import Path

current_dir = Path.cwd()
sub_dir = current_dir / '2026/day6'


import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra


def read_input(file):
    for line in file:
        left, rest = line.split("-", 1)
        first = int(left)
        numbers = set(int(x) for x in rest.split(","))
        area[first] = numbers

def add_edge(u, v, w=1):
    rows.append(u)
    cols.append(v)
    weights.append(w)
    rows.append(v)
    cols.append(u)
    weights.append(w)

input = 'input'
# input = 't1'
with open(f'{sub_dir}/{input}') as file:
    area = {}
    read_input(file)    

    rows, cols, weights = [], [], []

    for key in area:
        for inner in area[key]:
            add_edge(key, inner)

    n_nodes = max(max(rows), max(cols)) + 1
    graph = csr_matrix((weights, (rows, cols)), shape=(n_nodes, n_nodes))

    row_sums = graph.sum(axis=1).A1
    rows_with_sum_2 = row_sums == 2
    corners = np.flatnonzero(rows_with_sum_2)

    print(f'Corners: {corners}')

    dense = graph.toarray()
    dense = dense.astype(object).copy()

    for i in range(len(dense)):
        dense[0][i] = i
        dense[i][0] = i
    dense[0][0] = 0

    print("Adjacency matrix:")
    print(dense)
    # Run Dijkstra
    for corner in corners:
        distances, predecessors = dijkstra(graph, directed=False, indices=corner, return_predecessors=True)
        print(f'Distances from corner {corner}: { [d for d in distances if d in corner] }')
        print(f'Predecessors from corner {corner}: {predecessors}')


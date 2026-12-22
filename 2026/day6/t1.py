'''
DIJKSTRA(graph, start):
    for each vertex v in graph:
        distance[v] = infinity
        previous[v] = none

    distance[start] = 0
    unvisited = all vertices

    while unvisited is not empty:
        u = vertex in unvisited with smallest distance[u]

        if distance[u] == infinity:
            break  // remaining vertices are unreachable

        remove u from unvisited

        for each neighbor v of u:
            if v is in unvisited:
                new_distance = distance[u] + weight(u, v)

                if new_distance < distance[v]:
                    distance[v] = new_distance
                    previous[v] = u

    return distance, previous

'''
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

def dijkstra(graph, start):
    dist = {}
    prev = {}
    for v in graph:
        dist[v] = MAXINT
        prev[v] = None
    dist[start] = 0
    unvisited = set(graph.keys())

    while unvisited:
        u = min(unvisited, key=lambda vertex: dist[vertex])

        if dist[u] == MAXINT:
            break
        unvisited.remove(u)
        for v in graph[u]:
            if v in unvisited:
                d = dist[u] + 1
                if d < dist[v]:
                    dist[v] = d
                    prev[v] = u
    return dist, prev

def get_middls(needle, way, half_side):
    path = []
    current = needle
    while current is not None:
        path.append(current)
        current = way[current]
        if half_side + 1 == len(path):
            break
    return path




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

    for el in area:
        line = f'{el} ->'
        for inner in area[el]:            
            line += f' {inner},'
    
        print(f'{line}')


    if input == 't2':
        d, p = dijkstra(area, 3)
        print(f'd: {d}')
        print(f'p: {p}')
        m = get_middls(11, p, 2)
        print(f'm: {m}')
        sys.exit(0)


    # count how many edges are for elements
    corners = []
    for el in area:
        # print(f'{el} -> {len(area[el])}')
        if len(area[el]) == 2:
            corners.append(el)
    print(f'Corners: {corners}')

    # find path between corners
    d0, p0 = dijkstra(area, corners[0])
    print(f'corner: {corners[0]}')
    print(f'd: {d0}')
    print(f'p: {p0}')
    dist_2cor = {key: value for key, value in d0.items() if key in corners}
    print(f'Distances between corners: {dist_2cor}')
    opp_cand_lengths = {}
    for key, value in dist_2cor.items():
        if key == corners[0]:
            continue
        if value not in opp_cand_lengths:
            opp_cand_lengths[value] = 1
        else:
            opp_cand_lengths[value] += 1
    print(f'Opposite corner candidates: {opp_cand_lengths}')

    opps = []
    opposed_node_length = min(opp_cand_lengths, key=lambda x: opp_cand_lengths[x])
    opposed_node = next((key for key, value in dist_2cor.items() if value == opposed_node_length), None)
    opps.append(opposed_node)
    opps.append(corners[0])
    # adjust = {key: value for key, value in corners if key not in opps}
    adjust = [key for key in corners if key not in opps]

    print(f'Opposite corner: {opps}; Adjust: {adjust}')

    print(f'Adj nodes: {adjust[0]}, {adjust[1]}')
    side = d0[adjust[0]] / 2

    adj_mid = get_middls(adjust[0], p0, side)
    mid0 = adj_mid[-1]
    print(f'{adjust[0]}: Adj mid: {adj_mid}; mid0 {mid0}')


    d_opp, p_opp = dijkstra(area, opposed_node)
    mid1 = get_middls(adjust[1], p_opp, side)
    print(f'{adjust[1]}: Adj mid: {mid1}; mid1 {mid1[-1]}')

    md, mp = dijkstra(area, mid0)
    c = get_middls(mid1[-1], mp, side)
    print(f'Center: {c[-1]}')

    # d1, p1 = dijkstra(area, m1)

    # c = get_middls([opp_mid], p1, side)

    # print(f'Center: {c}')



    # base = corners[0]
    # for el in corners[1:]:
    #     start = corners[i]
    #     end = corners[j]
    #     print(f'Path from {start} to {end}')

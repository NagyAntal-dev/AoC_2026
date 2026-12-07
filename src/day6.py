from .utils import load_data
import networkx as nx
from math import isqrt
from networkx.algorithms.isomorphism import GraphMatcher



def get_graph(raw_data):
    def fix_graph_neighbors(G):
        # Check if all nodes are added
        missing_nodes = set()
        for node, edges in G.items():
            for edge in edges:
                if edge not in G:
                    missing_nodes.add(edge)

        for node in missing_nodes:
            G[node] = []

        # Check if all edges are bidirectional
        for node, edges in G.items():
            for edge in edges:
                if node not in G[edge]:
                    G[edge].append(node)
        return G

    G = {}
    for line in raw_data:
        node, edges = line.split("-")[0], line.split("-")[1].split(",")
        G[node] = edges

    return fix_graph_neighbors(G)

def part1(G):
    # Base case
    if len(G) == 1:
        return next(iter(G))

    # Identify boundary nodes
    removed_nodes = {
        node for node, edges in G.items()
        if len(edges) in [2, 3]
    }

    # Remove boundary nodes
    for node in removed_nodes:
        del G[node]

    # Remove connections to deleted nodes
    for node, edges in G.items():
        G[node] = [
            edge for edge in edges
            if edge not in removed_nodes
        ]

    return part1(G)

def get_grid_mapping(G):
    graph = nx.Graph(G)

    n = isqrt(graph.number_of_nodes())
    grid = nx.grid_2d_graph(n, n)

    matcher = GraphMatcher(graph, grid)

    if matcher.is_isomorphic():
        return matcher.mapping, n

    return None

def rotate(x, y, n):
    return n - 1 - y, x


def flip(x, y, n):
    return n - 1 - x, y


def translate(point, dx, dy):
    x, y = point
    return x + dx, y + dy


def transform(point, n, flipped, rotation):
    if flipped:
        point = flip(*point, n)

    for _ in range(rotation):
        point = rotate(*point, n)

    return point


def part2(G):
    IDS = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35)
    }

    mapping, n = get_grid_mapping(G)

    p1 = mapping['1']
    p2 = mapping['2']
    p3 = mapping['3']
    p2026 = mapping['2026']

    for flipped in [False, True]:
        for rotation in range(4):

            # Apply orientation
            p1_t = transform(p1, n, flipped, rotation)
            p2_t = transform(p2, n, flipped, rotation)
            p3_t = transform(p3, n, flipped, rotation)

            # Calculate translation using light 1
            dx = IDS['1'][0] - p1_t[0]
            dy = IDS['1'][1] - p1_t[1]

            # Translate reference lights
            p2_final = translate(p2_t, dx, dy)
            p3_final = translate(p3_t, dx, dy)

            # Check orientation
            if p2_final == IDS['2'] and p3_final == IDS['3']:

                # Transform the target light
                p2026_t = transform(p2026, n, flipped, rotation)
                result = translate(p2026_t, dx, dy)

                print(f"Part 2: {result}")
                return result

    



def day6(file_path):
    raw_data = load_data(file_path).splitlines()
    G = get_graph(raw_data)
    print(f"part 1: {part1(G.copy())}")
    part2(G)
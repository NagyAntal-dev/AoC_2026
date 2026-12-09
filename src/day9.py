from .utils import load_data
from pprint import pprint

DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

PRINT_COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0}

tiles = {
    "#": [],
    ".": None,
    "|": [(1, 0), (-1, 0)],
    "-": [(0, 1), (0, -1)],
    "F": [(0, 1), (1, 0)],
    "7": [(0, -1), (1, 0)],
    "L": [(-1, 0), (0, 1)],
    "J": [(-1, 0), (0, -1)],
}


def get_tiles(circuit):
    res = {}

    for i in range(len(circuit)):
        for j in range(len(circuit[i])):
            if circuit[i][j] == ".":
                res[(i, j)] = [t for t in tiles if t not in ["#", "."]]
            else:
                res[(i, j)] = [circuit[i][j]]

    return res


def is_compatible(tile1, tile2, direction):
    dr, dc = direction
    opposite = (-dr, -dc)

    connects1 = direction in tiles[tile1]
    connects2 = opposite in tiles[tile2]

    return connects1 == connects2


def get_possible_tiles(circuit, position):
    i, j = position
    valid_candidates = []

    for candidate in circuit[position]:
        valid = True

        for dr, dc in DIRECTIONS:
            neighbor = circuit.get((i + dr, j + dc), ["#"])

            # Check whether at least one shape in neighbor
            # is compatible with candidate.
            # If none are compatible:
            #   valid = False
            #   break
            if not any(is_compatible(candidate, n, (dr, dc)) for n in neighbor):
                valid = False
                break

        if valid:
            valid_candidates.append(candidate)

    return valid_candidates


def calculate_cost(circuit):
    total_cost = 0

    for (i, j), candidates in circuit.items():
        if len(candidates) == 1:
            total_cost += PRINT_COSTS[candidates[0]] * (1 + i + 1000 * j)

    return total_cost


def part1(circuit):
    while True:
        tmp = circuit.copy()

        for position in circuit:
            tmp[position] = get_possible_tiles(circuit, position)

        if tmp == circuit:
            break

        circuit = tmp

    print(f"Final cost: {calculate_cost(circuit)}")
    return circuit


def day9(file_path):
    data = load_data(file_path).splitlines()
    circuit = get_tiles(data)
    circuit = part1(circuit)

    """for i in range(len(data)):
        for j in range(len(data[i])):
            candidates = circuit[(i, j)]

            if len(candidates) == 1:
                print(candidates[0], end="")
            else:
                print(".", end="")

        print()
    """

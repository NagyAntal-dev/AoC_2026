from .utils import load_data
import math


def get_possible_trees(tree_a, tree_b):
    distance = tree_b[1] - tree_a[1]

    return [
        tree_a,
        tree_b,
        (tree_a[0] + distance, tree_a[1]),
        (tree_b[0] + distance, tree_b[1]),
    ]


def is_real_square(trees, pos_trees):
    for tree in pos_trees:
        if tree not in trees:
            return False
    return True


def part1(data):
    trees = []

    # Get all trees
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "#":
                trees.append((i, j))

    used_trees = []
    squares = 0
    for i, tree in enumerate(trees):
        tmp = [x for x in trees[i + 1 :] if x[0] == tree[0]]
        for item in tmp:
            pos_trees = get_possible_trees(tree, item)
            if is_real_square(trees, pos_trees):
                used_trees.append(pos_trees)
                squares += 1

    print(f"Part 1: {squares}")
    return squares

### PART 2 ###
def get_distance(tree_a, tree_b):
    return math.sqrt((tree_b[0] - tree_a[0]) ** 2 + (tree_b[1] - tree_a[1]) ** 2)

def get_possible_rotated_trees(tree_a, tree_b):
    dx = tree_b[0] - tree_a[0]
    dy = tree_b[1] - tree_a[1]

    rx = -dy
    ry = dx

    tree_c = (tree_a[0] + rx, tree_a[1] + ry)
    tree_d = (tree_b[0] + rx, tree_b[1] + ry)

    return [tree_a, tree_b, tree_c, tree_d]

def is_real_rotated_square(trees, pos_trees):
    for tree in pos_trees:
        if tree not in trees:
            return False
    return True

def part2(data):
    trees = []
    height = len(data)
    width = len(data[0])

    # Get all trees
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "#":
                trees.append((i, j))

    used_trees = set()
    squares = 0 
    for i, item in enumerate(trees):
        for itemb in trees[i + 1 :]:
            d = width - item[1]
            if d > get_distance(item, itemb):
                pos_trees = get_possible_rotated_trees(item, itemb)
                if is_real_rotated_square(trees, pos_trees) and frozenset(pos_trees) not in used_trees:
                    used_trees.add(frozenset(pos_trees))
                    squares += 1

    print(f"Part 2: {squares}")
    return squares


def day3(file_path):
    raw_data = load_data(file_path)
    data = [list(x) for x in raw_data.split("\n")]

    part1(data)
    part2(data)

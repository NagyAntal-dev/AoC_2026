from .utils import load_data
from sympy import symbols, linsolve
import re


def process_data(raw_data):
    dependencies = []

    for line in raw_data.splitlines():
        line = line.strip()

        # X is at 123,456
        if match := re.fullmatch(
            r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)", line
        ):
            name, x, y = match.groups()

            dependencies.append(
                (name, ["at", (int(x), int(y))])
            )

        # Y is -2,+8 from X
        elif match := re.fullmatch(
            r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line
        ):
            name, dx, dy, reference = match.groups()

            dependencies.append(
                (name, ["from", (int(dx), int(dy)), reference])
            )

        # Z is between X and Y
        elif match := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line
        ):
            name, ref1, ref2 = match.groups()

            dependencies.append(
                (name, ["between", ref1, ref2])
            )

        elif line:
            raise ValueError(f"Invalid instruction: {line}")

    return dependencies


def solve_coordinates(dependencies):
    variables = {}
    equations = []

    def get_variables(name):
        if name not in variables:
            variables[name] = symbols(f"{name}_x {name}_y")

        return variables[name]

    for name, instruction in dependencies:
        x, y = get_variables(name)

        match instruction[0]:

            case "at":
                px, py = instruction[1]

                equations.extend([
                    x - px,
                    y - py
                ])

            case "from":
                dx, dy = instruction[1]
                rx, ry = get_variables(instruction[2])

                equations.extend([
                    x - rx - dx,
                    y - ry - dy
                ])

            case "between":
                x1, y1 = get_variables(instruction[1])
                x2, y2 = get_variables(instruction[2])

                equations.extend([
                    2 * x - x1 - x2,
                    2 * y - y1 - y2
                ])

    unknowns = [
        variable
        for pair in variables.values()
        for variable in pair
    ]

    solutions = linsolve(equations, unknowns)

    if not solutions:
        raise ValueError("No solution exists")

    result = dict(zip(unknowns, next(iter(solutions))))

    coordinates = {}

    for name, (x, y) in variables.items():
        coordinates[name] = (result[x], result[y])

    return coordinates


def get_coordinates(name, coordinates):
    if name not in coordinates:
        raise ValueError(f"Unknown location: {name}")

    x, y = coordinates[name]

    if x.free_symbols or y.free_symbols:
        raise ValueError(
            f"Underdetermined coordinates: {name}\n"
            f"Symbolic coordinates: {x}, {y}\n"
            f"Unresolved variables: {x.free_symbols | y.free_symbols}"
        )

    return x, y


### PART 1 ###

def part1(coordinates):
    x, y = get_coordinates("SHOVEL", coordinates)

    print(f"Part 1: {x},{y}")


### PART 2 ###

def part2(coordinates):
    x, y = get_coordinates("X", coordinates)

    print(f"Part 2: {x},{y}")


### MAIN ###

def day7(file_path):
    raw_data = load_data(file_path)
    dependencies = process_data(raw_data)
    coordinates = solve_coordinates(dependencies)

    part1(coordinates)
    part2(coordinates)
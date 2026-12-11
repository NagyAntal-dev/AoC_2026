import re

from .utils import load_data
from collections import deque


def get_all_possible_moves(maze, position):
    x, y = position
    moves = []

    if y > 0 and maze[y - 1][x] != '#':
        moves.append((x, y - 1))

    if y < len(maze) - 1 and maze[y + 1][x] != '#':
        moves.append((x, y + 1))

    if x > 0 and maze[y][x - 1] != '#':
        moves.append((x - 1, y))

    if x < len(maze[0]) - 1 and maze[y][x + 1] != '#':
        moves.append((x + 1, y))

    return moves


def get_all_robots(maze):
    robots = []

    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == '@':
                robots.append((x, y))

    return robots


def get_all_shelters(maze):
    shelters = []

    for y, row in enumerate(maze):
        for x, cell in enumerate(row):
            if cell == 'S':
                shelters.append((x, y))

    return shelters


def get_distances(maze):
    shelters = get_all_shelters(maze)

    queue = deque(shelters)
    distances = {shelter: 0 for shelter in shelters}

    while queue:
        position = queue.popleft()

        for move in get_all_possible_moves(maze, position):
            if move not in distances:
                distances[move] = distances[position] + 1
                queue.append(move)

    return distances


def part1(mazes):
    res = 1

    for maze in mazes:
        tmp = 0
        robots = get_all_robots(maze)
        distances = get_distances(maze)

        for robot in robots:
            if robot in distances:
                distance = distances[robot]
                tmp += distance

                print(f"Robot at {robot}: {distance} moves to shelter.")
            else:
                print(f"Robot at {robot}: No reachable shelter.")
        res *= tmp
    print(f"Part 1: {res}")


def print_maze(maze):
    for row in maze:
        print("".join(row))


def day10(file_path):
    raw_data = load_data(file_path)

    mazes = [
        maze.splitlines()
        for maze in re.split(r'\n\s*\n', raw_data.strip())
    ]

    part1(mazes)
from .utils import load_data
import re

def part1(mazes):
    pass

def print_maze(maze):
    for row in maze:
        print("".join(row))

def day10(file_path):
    raw_data = load_data(file_path)
    mazes = [ x.split("\n") for x in re.split(r'^\n', raw_data, flags=re.MULTILINE)]
    print_maze(mazes[0])
from .utils import load_data
from enum import Enum

WAYPOINTS = ['r','o','y','g','b','v']

def part1(data):
    current = 0
    step = 0

    while data:
        tmp = WAYPOINTS.index(data.pop(0))

        if tmp - current > 0:
            step += tmp - current
        elif tmp - current == 0:
            step += 6
        else:
            step += (tmp - current)%6

        current = tmp

    print(f"Part 1: {step}")
        


def day2(input_file):
    raw_data = load_data(input_file)
    data = list(raw_data)
    part1(data)
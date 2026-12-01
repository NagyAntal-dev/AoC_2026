from collections import Counter

### Day 1 ###
from .utils import load_data

def day1(input_file):
    raw_data = load_data(input_file)
    data = [int(x) for x in raw_data.split('\n') if x.strip() != '']
    part1 = sorted(dict(Counter(data)).items(), key=lambda x: x[1], reverse=True)[:3]
    part2 = sorted(dict(Counter(data)).items(), key=lambda x: x[1], reverse=False)[:3]
    print(f"Day 1 - Part 1: {part1[0][0] * part1[1][0] * part1[2][0]}")
    print(f"Day 1 - Part 2: {part2[0][0] * part2[1][0] * part2[2][0]}")
from .utils import load_data

def process_data(raw_data):
    lines = []
    for line in raw_data:
        line = line.replace("acc = ", "")
        if "if" in line:
            line += " else acc"
        lines.append(line)
    return lines

def part1(prog_lines, item_number):
    acc = item_number
    for line in prog_lines:
        acc = eval(line, {"__builtins__": {}}, {"acc": acc})
    return acc

def day11(file_path):
    raw_data = load_data(file_path).splitlines()
    prog_lines = process_data(raw_data)

    part1_result = part1(prog_lines, 2026)
    print(f"Part 1: {part1_result}")
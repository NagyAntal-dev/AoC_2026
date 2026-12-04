from .utils import load_data
# range(1, n + 1)


def is_valid(cols):
    for col in cols:
        col = col.replace("?", "")
        if len(set(col)) != 1 and len(col) != 0:
            return False
    return True


def get_min_instructions(barcode):
    for k in range(1, len(barcode) + 1):
        cols = [barcode[i::k] for i in range(k)]
        if is_valid(cols):
            return k


def part1(data):
    num_instructions = 0
    for item in data:
        num_instructions += get_min_instructions(item)
    print(f"Part 1: {num_instructions}")

def part2(data):
    barcode = ''.join(data)
    print(f"Part 2: {get_min_instructions(barcode)}")


def day4(file_path):
    data = load_data(file_path).splitlines()
    part1(data)
    part2(data)

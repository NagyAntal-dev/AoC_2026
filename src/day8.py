from .utils import load_data
import math


def eval_step(seed, step):
    if step == 0:
        return seed+seed[0]
    new_part = seed[step:step+step+1]

    #print(f"Step: {step+1}, Seed: {seed}, New part: {new_part}, Reversed new part: {new_part[::-1]}")

    return seed + new_part[::-1]

def part1(seed, password_start, password_length):
    step = 0
    while len(seed) < (password_start + password_length):
        seed = eval_step(seed, step)
        step += 1
    return seed[password_start:password_start + password_length]

### Part 2 ###
def get_length(seed, n):
    return len(seed) + n * (n + 1) // 2

def get_step(position, seed_length):
    if position <= seed_length:
        return 0

    return math.ceil(
        (math.sqrt(1 + 8 * (position - seed_length)) - 1) / 2
    )

def get_char(seed, position):
    if position <= len(seed):
        return seed[position - 1]

    n = get_step(position, len(seed))
    length = get_length(seed, n)

    original_position = length - position + n

    return get_char(seed, original_position)

def part2(seed, password_start, password_length):
    password_start += 100000000000000

    password = ""

    for position in range(password_start, password_start + password_length + 1):
        password += get_char(seed, position)

    return password
    

def day8(file_path):
    raw_data = load_data(file_path).splitlines()
    seed = raw_data[0].split(": ")[1]
    password_start = int(raw_data[1].split(": ")[1])-1
    password_length = int(raw_data[2].split(": ")[1])

    print(f"Seed: {seed}")
    print(f"Password start: {password_start}")
    print(f"Password length: {password_length}")

    print(f"Part 1: {part1(seed, password_start, password_length)}")
    print(f"Part 2: {part2(seed, password_start, password_length)}")


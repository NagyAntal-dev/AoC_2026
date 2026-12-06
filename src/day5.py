import re
from .utils import load_data
from itertools import product


class Button:
    def __init__(self, label):
        self.label = label
        self.is_num = bool(re.fullmatch(r"\[\d+\]", label))

    def operation(self, digits):
        if match := re.fullmatch(r"\[(\d+)\]", self.label):
            ### Append ###
            if digits == "0":
                return match.group(1)
            return digits + match.group(1)
        elif match := re.fullmatch(r"\[\*(\d+)\]", self.label):
            ### Multiply ###
            return str(int(digits) * int(match.group(1)))

        elif match := re.fullmatch(r"\[/(\d+)\]", self.label):
            ### Divide ###
            return str(int(digits) // int(match.group(1)))

        elif match := re.fullmatch(r"\[(\d+)->(\d+)\]", self.label):
            ### Replace ###
            digits = digits.replace(match.group(1), match.group(2))
            return digits

        elif self.label == "[oct]":
            ### Octal ###
            digits = int(digits)
            return oct(int(digits))[2:]

        elif self.label == "[bksp]":
            ### Backspace ###
            if len(digits) == 1:
                return "0"
            return digits[:-1]

        else:
            raise ValueError(f"Unknown button: {self.label}")

    def __repr__(self):
        return self.label

def run_buttons(buttons):
    digits = "0"
    for button in buttons:
        if button:
            digits = button.operation(digits)
    return int(digits)

def part1(buttons):
    length = 3
    res = set()
    for i in range(1, 3):
        combos = list(product(buttons, repeat=length))
        for item in combos:
            res.add(run_buttons(item))
    print(f"Part 1: {sum(list(res))}")

def part2(buttons):
    visited = {0}
    queue = [0]
    distinct_ending_numbers = set()

    while queue:
        current = queue.pop(0)

        for button in buttons:
            result = button.operation(str(current))

            if 0 <= int(result) <= 9999 and int(result) not in visited:
                visited.add(int(result))
                queue.append(int(result))
                distinct_ending_numbers.add(int(result))

    print(sum(list(distinct_ending_numbers)))



def day5(file_path):
    raw_data = load_data(file_path)
    data = raw_data.split()

    buttons = [Button(item) for item in data]
    part1(buttons)
    part2(buttons)

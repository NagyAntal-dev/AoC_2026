from .utils import load_data

WAYPOINTS = ["r", "o", "y", "g", "b", "v"]


def part1(data, show_res = True):
    current = 0
    step = 0

    while data:
        tmp = WAYPOINTS.index(data.pop(0))

        if tmp - current > 0:
            step += tmp - current
        elif tmp - current == 0:
            step += 6
        else:
            step += (tmp - current) % 6

        current = tmp

    if show_res:
        print(f"Part 1: {step}")

    return step

def part2(data):
    best_prog = ""
    while data:
        curr_max = 0
        curr_max_wp = ""
        checked_wps = []

        tmp = list(set(data))
        for i in range(len(tmp)):
            if part1(list(best_prog + tmp[i]), show_res=False) > curr_max and tmp[i] not in checked_wps:
                curr_max = part1(list(best_prog + tmp[i]), show_res=False)
                curr_max_wp = tmp[i]
                checked_wps.append(tmp[i])

        best_prog += curr_max_wp
        data.remove(curr_max_wp)

    print(f"Part 2: {best_prog}")
    print(f"Part 2 score: {part1(list(best_prog), show_res=False)}")

def day2(input_file):
    raw_data = load_data(input_file)
    data = list(raw_data)
    part1(data.copy())
    part2(data)
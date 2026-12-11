from src.example import greetings
from src.day1 import day1
import argparse

def main(day, input_file):
    match day:
        case 1:
            day1(input_file)
        case 2:
            from src.day2 import day2
            day2(input_file)
        case 3:
            from src.day3 import day3
            day3(input_file)
        case 4:
            from src.day4 import day4
            day4(input_file)
        case 5:
            from src.day5 import day5
            day5(input_file)
        case 6:
            from src.day6 import day6
            day6(input_file)
        case 7:
            from src.day7 import day7
            day7(input_file)
        case 8:
            from src.day8 import day8
            day8(input_file)
        case 9:
            from src.day9 import day9
            day9(input_file)
        case 10:
            from src.day10 import day10
            day10(input_file)
        case 11:
            from src.day11 import day11
            day11(input_file)
        case _:
            print(f"Day {day} is not implemented yet.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=str, default="./test.txt", help="Path to the input file")
    parser.add_argument("-d","--day", type=int, default=1, help="Day of the challenge")
    args = parser.parse_args()

    main(args.day, args.input)

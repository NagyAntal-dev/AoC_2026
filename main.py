from src.example import greetings
from src.proba import proba

def main():
    print(greetings("Alice"))
    print(proba("./inputs/proba.txt").split('\n'))


if __name__ == "__main__":
    main()

"""Marks Tool - print a short report for a list of marks."""
from config import load_env
from stats  import average, highest,lowest,PASS_count
MARKS = [72,65,88,91,54]

def main():
    settings = load_env()

    print(settings["APP_NAME"])
    print("count :", len(MARKS))
    print("Average:", average (MARKS))
    print("Highest:", highest (MARKS))
    print("lowest:",lowest(MARKS))
    pass_mark=int(settings["PASS_MARK"])
    print("passed:",PASS_count(MARKS,pass_mark), "of", len(MARKS))

if __name__ == "__main__":
   main()


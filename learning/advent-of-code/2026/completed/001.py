import pathlib
import math

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "001-input-sml.txt"
    fileName = "001-input.txt"

    try:
        fp = open(str(filePath) + "/" + fileName, 'r')

        solution1 = 0
        solution2 = 0

        ids = {}

        rowCount = 0
        for line in fp:
            rowCount += 1
            if line[-1] == "\n":
                line = line[:-1]
            if line in ids:
                ids[line] += 1
            else:
                ids[line] = 1

        # print("ids:", ids)

        topThree = map(int,sorted(ids, key=ids.get, reverse=True)[:3])
        botThree = map(int,sorted(ids, key=ids.get)[:3])
        
        solution1 = math.prod(topThree)
        solution2 = math.prod(botThree)

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)
        
    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

main()
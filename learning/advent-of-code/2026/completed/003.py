import pathlib

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "003-input-sml.txt"
    fileName = "003-input.txt"

    try:
        fp = open(str(filePath) + "/" + fileName, 'r')

        solution1 = 0
        solution2 = 0

        map = []

        rowCount = 0
        for line in fp:
            rowCount += 1
            if line[-1] == "\n":
                line = line[:-1]
            map.append(line)

        for a in range(len(map)):
            for b in range(len(map[a])):
                if map[a][b] == '#':
                    for c in range(1, min(len(map) - a, len(map[a]) - b)):
                        if map[a + c][b + c] == '#' and map[a + c][b] == '#' and map[a][b + c] == '#':
                            # print(f"found square at: {a}, {b}, with width of {c}")
                            solution1 += 1

        for a in range(len(map)):
            for b in range(len(map[a])):
                if map[a][b] == '#':
                    for c in range(1, len(map)-1):
                        for d in range(1, len(map[a])-1):
                            if a+c < len(map) and b+d < len(map) and a+d < len(map) and b-c >= 0 and a+c+d < len(map) and b+d-c < len(map):
                                if map[a+c][b+d] == '#' and map[a+d][b-c] == '#' and map[a+c+d][b+d-c] == '#':
                                    # print(f"found diagonal square at: {a}, {b}, with offsets {c}, {d}")
                                    solution2 += 1

        solution2 += solution1

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)
        
    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

main()
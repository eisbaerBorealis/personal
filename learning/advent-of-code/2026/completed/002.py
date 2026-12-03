import pathlib

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "002-input-sml.txt"
    fileName = "002-input.txt"

    try:
        fp = open(str(filePath) + "/" + fileName, 'r')

        solution1 = 0
        solution2 = 0

        instructions = ""
        for line in fp:
            if line[-1] == "\n":
                line = line[:-1]
            instructions = line

        path = "roygbv"

        position = "r"

        instructions2 = {
            "r": 0,
            "o": 0,
            "y": 0,
            "g": 0,
            "b": 0,
            "v": 0
        }

        for i in instructions:
            pos1 = path.find(position)
            pos2 = path.find(i)
            if pos1 == -1 or pos2 == -1:
                print("Error: position or i not found in path")
                break
            diff = pos2 - pos1
            
            solution1 += diff
            if diff <= 0:
                solution1 += 6

            instructions2[i] += 1

            position = i

        position = "r"

        while sum(instructions2.values()) > 0:
            bestPath = "r"
            longestPath = 0
            for i in path:
                if instructions2[i] > 0:
                    pos1 = path.find(position)
                    pos2 = path.find(i)
                    diff = pos2 - pos1
                    
                    if diff <= 0:
                        diff += 6
                    if diff > longestPath:
                        longestPath = diff
                        bestPath = i

            solution2 += longestPath
            instructions2[bestPath] -= 1
            position = bestPath
            
        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)
        
    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

main()
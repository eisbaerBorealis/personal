import pathlib
import re
from itertools import product

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "005-input-sml.txt"
    fileName = "005-input.txt"

    try:
        fp = open(str(filePath) + "/" + fileName, 'r')

        solution1 = 0
        solution2 = 0

        buttons = []

        rowCount = 0
        for line in fp:
            rowCount += 1
            if line[-1] == "\n":
                line = line[:-1]
            buttons = line.split(" ")

        print(f"buttons: {buttons}")

        sets = list(product(buttons, repeat=1))
        sets.extend(list(product(buttons, repeat=2)))
        sets.extend(list(product(buttons, repeat=3)))

        nums = set()
        for s in sets:
            # print(s)
            tempNum = 0
            for com in s:
                # print(f"  com: {com}")
                if re.fullmatch(r"\[\d\]", com):
                    tempNum = int(str(tempNum) + com[1])
                    # print(f"  found [d], com is {com}, tempNum is now {tempNum} for set {s}")
                elif re.fullmatch(r"\[\*\d\]", com):
                    tempNum *= int(com[2])
                    # print(f"  found [*d], com is {com}, tempNum is now {tempNum} for set {s}")
                elif re.fullmatch(r"\[\/\d\]", com):
                    tempNum //= int(com[2])
                    # print(f"  found [\/d], com is {com}, tempNum is now {tempNum} for set {s}")
                elif re.fullmatch(r"\[\d->\d\]", com):
                    # change tempNum to string, replace all instances of the first digit with the second digit, then convert back to int
                    tempNum = int(str(tempNum).replace(com[1], com[4]))
                    # print(f"  found [d->d], com is {com}, tempNum is now {tempNum} for set {s}")
                elif com == "[oct]":
                    # convert tempNum to octal string, then convert back to int
                    # print(f"    oct tempNum is {oct(tempNum)}")
                    tempNum = int(oct(tempNum)[2:])
                    # print(f"  found [oct], com is {com}, tempNum is now {tempNum} for set {s}")
                elif com == "[bksp]":
                    # convert tempNum string, remove rightmost digit, if empty set to 0, then convert back to int
                    tempNum = str(tempNum)[:-1]
                    if len(tempNum) == 0:
                        tempNum = 0
                    tempNum = int(tempNum)
                    # print(f"  found [bksp], com is {com}, tempNum is now {tempNum} for set {s}")

            if not tempNum in nums:
                nums.add(tempNum)
                # print(f"  adding {tempNum} to nums, set is {s}")

        solution1 = sum(nums)

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)
        
    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

main()
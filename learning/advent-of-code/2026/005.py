import pathlib
import re
from itertools import product
import time
from datetime import datetime

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    fileName = "005-input-sml.txt"
    # fileName = "005-input.txt"

    start = time.perf_counter()
    print(f"Starting at {datetime.now().strftime("%H:%M:%S")}")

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

        nums1 = set()
        nums2 = set()

        sets = list(product(buttons, repeat=1))
        sets.extend(list(product(buttons, repeat=2)))
        sets.extend(list(product(buttons, repeat=3)))

        for s in sets:
            if s[0] == "[bksp]":
                sets.remove(s)

        while len(sets) > 0:
            s = sets.pop()
            tempNum = evaluateSet(s)

            # print(f"  tempNum is {tempNum} for set {s}")
            if tempNum > 9999:
                # print(f"  tempNum is {tempNum} for set {s}, skipping because > 9999")
                continue

            if len(s) <= 3:
                if not tempNum in nums1:
                    nums1.add(tempNum)
                    # print(f"  adding {tempNum} to nums1, set is {s}")

            if not tempNum in nums2:
                nums2.add(tempNum)
                # print(f"  adding {tempNum} to nums2, set is {s}")
            
            # add new buttons to the sets list
            if len(s) >= 3 and len(s) < 10:
                for b in buttons:
                    # if button is \[\d\], s[-2] is \[\d\] and s[-1] is \[bksp\], then skip this button
                    if len(s) >= 2 and re.fullmatch(r"\[\d\]", b) and re.fullmatch(r"\[\d\]", s[-2]) and s[-1] == "[bksp]":
                        continue
                    elif len(s) >= 2 and b == "[bksp]" and s[-2] == "[bksp]" and re.fullmatch(r"\[\*\d\]", s[-1]) :
                        continue
                    # make separate copy of s
                    newSet = list(s)
                    newSet.append(b)
                    # print(f"  adding new set: {newSet}")
                    sets.append(newSet)

        solution1 = sum(nums1)
        solution2 = sum(nums2)

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)

        end = time.perf_counter()
        print(f"Execution time: {(end - start):.4f} seconds")

    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

def evaluateSet(buttons):
    tempNum = 0
    for com in buttons:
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

    return tempNum

main()
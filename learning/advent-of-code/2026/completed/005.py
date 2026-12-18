import pathlib
import re
from datetime import datetime

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "005-input-sml.txt"
    fileName = "005-input.txt"

    start = datetime.now()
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

        sets = {}

        for b in buttons:
            val = evaluateSet([b])
            if val not in sets:
                sets[val] = [b]

        # print(f"sets: {sets}")

        prevLen = 0
        currLen = len(sets)

        safetyCounter = 0
        while prevLen != currLen:
            safetyCounter += 1
            safetyLimit = 15
            if safetyCounter > safetyLimit:
                print(f"Safety counter exceeded {safetyLimit} iterations, breaking loop.")
                break
            prevLen = currLen
            newSets = {}
            for s in sets:
                for b in buttons:
                    newSet = sets[s] + [b]
                    # print(f"  testing set {newSet}")
                    val = evaluateSet(newSet)
                    if val <= 9999 and val not in sets and val not in newSets:
                        newSets[val] = newSet
                        
            sets = sets | newSets
            currLen = len(sets)
            if prevLen == currLen:
                print(f"  no new sets found on loop {safetyCounter}, breaking loop.")

        solution1 = 0
        solution2 = 0

        for s in sets:
            solution2 += int(s)
            if len(sets[s]) <= 3:
                solution1 += int(s)

            # print(f"  {sets[s]} = {s}")

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)

        end = datetime.now()
        totalSeconds = (end - start).total_seconds()
        if totalSeconds >= 10:
            print(f"Execution time: {totalSeconds:.0f} seconds")
        else:
            print(f"Execution time: {totalSeconds:.4f} seconds")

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
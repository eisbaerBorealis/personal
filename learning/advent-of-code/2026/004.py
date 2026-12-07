import pathlib
from datetime import datetime

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "004-input-sml.txt"
    fileName = "004-input.txt"

    try:
        fp = open(str(filePath) + "/" + fileName, 'r')
        print(datetime.now().strftime("%H:%M:%S")) 

        solution1 = 0
        solution2 = 0

        barcodes = []

        rowCount = 0
        for line in fp:
            rowCount += 1
            if line[-1] == "\n":
                line = line[:-1]
            barcodes.append(line)

        chars = "roygbv"

        barcodeCount = 0
        for barcode in barcodes:
            barcodeCount += 1
            if barcodeCount % 100 == 0:
                print(f"Processing barcode #{barcodeCount}")
            # print(f"Processing barcode: {barcode}")
            found = False
            i = 1
            smlCode = ""
            while not found or i < len(barcode):
                tempCode = "0" * i
                while not found and len(tempCode) <= i:
                    code = "".join(chars[int(digit)] for digit in tempCode)
                    # print(f"  Checking code: {code} (from {tempCode}) for barcode: {barcode}")

                    goodCode = True
                    for j in range(len(barcode)):
                        if barcode[j] != "?":
                            # print(f"    Checking char {barcode[j]} at position {j}")
                            # code is "rgb"
                            if barcode[j] != code[j%len(code)]:
                                # print(f"      Mismatch found: barcode char {barcode[j]} != code char {code[j%len(code)]}")
                                goodCode = False
                                break

                    if goodCode:
                        smlCode = code
                        found = True
                        # print(f"  Found matching code: {smlCode} for barcode: {barcode}")

                    if not found:
                        codeLength = len(tempCode)
                        codeNum = int(tempCode, 6) + 1
                        digits = []
                        while codeNum > 0:
                            digits.append(str(codeNum % 6))
                            codeNum //= 6
                        tempCode = "".join(reversed(digits)).rjust(codeLength, "0")
                        # print(f"    No match found for code: {code} for barcode: {barcode}. Incrementing tempCode to {tempCode}.")
                    else:
                        break

                    # print(f"  Incremented tempCode to: {tempCode}")

                
                i += 1
                # found = True

            solution1 += len(smlCode)

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)
        print(datetime.now().strftime("%H:%M:%S")) 
        
    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

main()
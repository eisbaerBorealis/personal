import pathlib

def main():
    filePath = pathlib.Path(__file__).parent.absolute()
    # fileName = "004-input-sml.txt"
    fileName = "004-input.txt"

    try:
        fp = open(str(filePath) + "/" + fileName, 'r')

        solution1 = 0
        solution2 = 0

        barcodes = []
        megaBarcode = ""

        rowCount = 0
        for line in fp:
            rowCount += 1
            if line[-1] == "\n":
                line = line[:-1]
            barcodes.append(line)
            megaBarcode += line

        chars = "roygbv"

        barcodes.append(megaBarcode)
        for barcode in barcodes:
            # print(f"Processing barcode: {barcode}")
            found = False
            i = 1
            smlCode = ""
            while not found and i < len(barcode):
                tempCode = ["?"] * i
                # print(f"  Checking tempCode: {tempCode}")

                badCode = False
                for j in range(len(barcode)):
                    if barcode[j] != "?" and tempCode[j % i] == "?":
                        tempCode[j%i] = barcode[j]
                    if barcode[j] != "?" and barcode[j] != tempCode[j % i]:
                        badCode = True
                        # print(f"    Bad code found at j={j}: barcode[{j}]={barcode[j]} != tempCode[{j % i}]={tempCode[j % i]}")
                        break

                if not badCode:
                    smlCode = "".join(tempCode)
                    # print(f"    Found valid code: {smlCode}")
                    if barcode == megaBarcode:
                        solution2 += len(smlCode)
                    else:
                        solution1 += len(smlCode)
                    found = True
                    break

                i += 1

            if not found:
                # print(f"    No valid code found for barcode: {barcode}")
                solution1 += len(barcode)

        print("part 1 solution:", solution1)
        print("part 2 solution:", solution2)
        
    except FileNotFoundError:
        print("\nError: File not found. Please make sure " + fileName + " is in this program's folder and restart the program.")

main()
rowsize = int(input("Enter the number of rows for the diamond pattern: "))
if rowsize % 2 == 0:
    halfDiamRows = int(rowsize / 2)
else:
    halfDiamRows = int((rowsize / 2) + 1)
space = halfDiamRows - 1
for i in range(1, halfDiamRows + 1):
    for j in range(1, space + 1):
        print( end=" ")
    space = space - 1
    num = 1
    for j in range(2*i-1):
        print(end = str(num))
        num = num + 1
    print()
space = 1
for i in range(1, halfDiamRows):
    for j in range(1, space + 1):
        print(end=" ")
    space = space + 1
    num = 1
    for j in range(1 , 2 * (halfDiamRows - i)):
        print(end = str(num))
        num = num + 1
    print()


    
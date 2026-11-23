col = int(input("Enter number of column -->  "))

for x in range(col):
    for y in range(1, col + 1):
        print(x, "x", y, "=", x * y, end="\t")
    print()    
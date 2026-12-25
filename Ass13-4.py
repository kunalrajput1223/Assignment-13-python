def DisplayBinary(No):
    Binary = ""

    while No > 0:
        Rem = No % 2
        Binary = str(Rem) + Binary
        No = No // 2

    print(Binary)

DisplayBinary(10)
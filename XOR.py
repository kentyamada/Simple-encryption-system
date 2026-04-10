key = "password"
msg = "ergnihawrgiuhpaierubglibealjhbliugboiuwbeoiuygbfirhbwlitybewoiquhwijanbkjfbaf,dnb,gmvbcclhblieauriubglibfljhbivh78erubvjheb jhbjhb"
def MakeMatrix(ls: list[str]) -> list[list[list[str]]]:
        PreMatrix = [ls[i:i+4] for i in range(0,len(ls),4)]
        Full = [PreMatrix[x:x+4] for x in range(0,len(PreMatrix),4)]
        return Full
def XOR(Plaintxt,key):
    MsgBinaryInitial = []
    KeyBinaryInitial = []
    MsgBinary = []
    KeyBinary = []
    FinalList = []
    for i in range(len(Plaintxt)):
        A = ord(Plaintxt[i])
        Byte = format(A, '08b')
        MsgBinaryInitial.append(Byte)
    for i in range(len(MsgBinaryInitial)):
        for g in range(len(MsgBinaryInitial[i])):
            MsgBinary.append(str(MsgBinaryInitial[i][g]))
    for i in range(len(key)):
        A = ord(key[i])
        Byte = format(A, "08b")
        KeyBinaryInitial.append(Byte)
    for i in range(len(KeyBinaryInitial)):
        for g in range(len(KeyBinaryInitial[i])):
            KeyBinary.append(str(KeyBinaryInitial[i][g]))
    FinalList = [str(int(MsgBinary[i])*int(KeyBinary[(i%len(KeyBinary))])) for i in range(0,len(MsgBinary))]
    Product = MakeMatrix(FinalList)
    return Product

A = XOR(msg,key)
print(A)

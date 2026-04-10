from matrix_utils import ListToMatrix

def SubBytes(key: str, ls: list[list[list[list[str]]]], i_mtrx: list[list[list[str]]]) -> list[list[list[str]]]:
        S_box = ls[int(key[-1])-1]
        ls3 = []
        for b in range(len(i_mtrx)):
            for c in range(len(i_mtrx[b])):
                for d in range(len(i_mtrx[b][c])):
                    row = int(i_mtrx[b][c][d][-1], 16)
                    col = int(i_mtrx[b][c][d][0], 16)
                    ls3.append(''.join(S_box[row][col]))
        FinalMatrix = ListToMatrix(ls3)
        return FinalMatrix
def padding(ls: list[list[list[str]]], n):
        list = []
        FullMatrix = []
        for a in range(len(ls)):
            for b in range(len(ls[a])):
                for c in range(len(ls[a][b])):
                    list.append(ls[a][b][c])
        initial = len(list) % n
        a = hex(initial)
        for i in range(int(a)):
            list.append(str(a))
        for rows in range(len(list)):
            FourSeparated = [list[i:i+4] for i in range(0,len(list),4)]
            FullMatrix = [FourSeparated[i:i+4] for i in range(0,len(FourSeparated),4)]
        return FullMatrix
def ShiftRow( ls: list[list[list[str]]]):
        N = -1
        ls3 = []
        ls4 = []
        FinalMatrix = []
        x = ls
        for a in range(len(x)):
            for b in range(len(x[a])):
                N += 1
                ls4.append(x[a][b][N:]+ x[a][b][:N])
            ls3.append(ls4)
            ls4 = []
        return ls3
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
import os
import random
import string
from pathlib import Path
from S_box_diffusion import S_boxs

class AES():
    def __init__(self):
        self.key_length = 16
        self.encryption_rounds = 1
        self.S_box = S_boxs
    def make_key(self) -> str:
        characters = string.ascii_letters + string.digits + string.punctuation
        raw_key = ''.join(random.choice(characters) for i in range(self.key_length))
        S_boxes = [1,2,3]
        S_box_key = random.choices(S_boxes, k = 1)
        key = raw_key.__add__(str(S_box_key[0]))
        return key
    def MakeMatrix(self, ls: list[str]) -> list[list[list[str]]]:
        Premtrx = [ls[i:i+4] for i in range(0,len(ls),4)]
        Full = [Premtrx[x:x+4] for x in range(0,len(Premtrx),4)]
        return Full
    

    # MultiplyMatrix Function


    def XOR(self,Plaintxt,key):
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
        Product = self.MakeMatrix(FinalList)
        return Product
    def SubBytes(self,key: str, ls: list[list[list[list[str]]]]) -> list[list[list[str]]]:
        S_box = ls[int(key[-1])-1]
        ls3 = []
        for b in range(len(self.i_mtrx)):
            for c in range(len(self.i_mtrx[b])):
                for d in range(len(self.i_mtrx[b][c])):
                    row = int(self.i_mtrx[b][c][d][-1], 16)
                    col = int(self.i_mtrx[b][c][d][0], 16)
                    ls3.append(''.join(S_box[row][col]))
        FinalMatrix = self.MakeMatrix(ls3)
        return FinalMatrix
    def padding(self,ls: list[list[list[str]]], n):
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
    def ShiftRow(self, ls: list[list[list[str]]]):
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
    

    # MixCols Function


    def enc(self):
        dir_path: Path = Path("/Users/kentyamada/Desktop/files/files_to_encrypt")
        self.files: list[str] = [os.path.join(dir_path, x) for x in os.listdir(dir_path) if x not in (".DS_Store", ".git")]
        self.aenc_ls = []
        polish = []
        # setup
        print("files to ecnrypt: ", self.files)
        check = input("Continue? (yes or no): ")
        if check.lower() != "yes":
            print("Exiting")
        for file_idx in range(len(self.files)):
            with open(self.files[file_idx], "rb") as b:
                bits = b.read()
            hx_ls = [f"{b:02x}" for b in bits]
            f_mtrx = [hx_ls[i:i+4] for i in range(0,len(hx_ls),4)]
            self.i_mtrx = [f_mtrx[x:x+4] for x in range(0,len(f_mtrx),4)]
            print(self.i_mtrx[-1])
            for y in range(self.encryption_rounds):
                self.key = self.make_key()
                self.ShiftRow(self.SubBytes(self.key,S_boxs))
                # self.MixCol()
                # self.XOR(self.key,self.aenc_ls) # change self.aenc_ls
                polish = bytes.fromhex(''.join(self.aenc_ls))
                # with open(self.files[file_idx], "wb") as file:
                    # file.write(polish)
                print("encrypted: ", self.files[file_idx])
# DECRYPT
#--------------------------------------------------------------------------------#
    def dec(self):
        key = input("Enter key: ")
        if len(key) != 17:
            print("invalid key")
            exit()
        dir_path = Path("/Users/kentyamada/Desktop/files/files_to_encrypt")
        self.paths = [os.path.join(dir_path, x) for x in os.listdir(dir_path)]
        for file_idx in range(len(self.paths)):
            with open(self.paths[file_idx], "rb") as b:
                bits = b.read()
            hx_ls = [f"{b:02x}" for b in bits]
            f_mtrx = [hx_ls[i:i+4] for i in range(0,len(hx_ls),4)]
            self.i_mtrx = [f_mtrx[x:x+4] for x in range(0,len(f_mtrx),4)]
            for rnd_idx in range(self.encryption_rounds):
                self.XOR
                





if __name__ == "__main__":
    main = AES()
    main.enc()
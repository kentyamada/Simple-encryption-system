import os
import random
import string
from pathlib import Path
from S_box_diffusion import S_boxs
from matrix_utils import MixCol, MultiplyMatrix,ListToMatrix
from aes_transformations import SubBytes, ShiftRow, padding,XOR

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
                ShiftRow(SubBytes(self.key,S_boxs,self.i_mtrx))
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
                XOR
                





if __name__ == "__main__":
    main = AES()
    main.enc()
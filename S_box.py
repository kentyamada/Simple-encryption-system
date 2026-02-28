import random

S_boxs = []
S_box = []
pairs = []
for i in range(3):
    pairs = random.choices("0123456789ABCDEF", k=32)
    for x in range(16):
        row = [pairs[i:i+2] for i in range(0, 32, 2)]
        S_box.append(row)
    S_boxs.append(list(S_box))
with open("S_box_diffusion.py", "w") as f:
    f.write("S_boxs = " + str(S_boxs))
        
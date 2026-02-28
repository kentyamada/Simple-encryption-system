list1 = [[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]],[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]],[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]],[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]]]
def Mat_check(mat:list[list]) -> bool:
    if not mat:
        return False
    else:
        return True
    
def MultiplyMatrix(mat1:list[list],mat2: list[list]):
    Viable = Mat_check(mat1)
    Viable = Mat_check(mat2)
    mat1_d = {
        "row": len(mat1),
        "col": len(mat2[0])
        }
    mat2_d = {
        "row": len(mat1), 
        "col":len(mat2[0])
        }
    if mat1_d["row"] == mat2_d["col"]:
        Multipliable: bool = True
    else:
        Multipliable: bool = False
    

    
    


def MixCol(ls: list[list[list[str]]]):
    for a in range(len(ls)):
        for b in range(len(ls[a])):
            ls[a][b]
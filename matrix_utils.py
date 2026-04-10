list1 = [[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]],[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]],[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]],[["1", "2", "3", "4"], ["5", "6", "7", "8"], ["9", "10", "11", "12"], ["13", "14", "15", "16"]]]
def normalize_matrix(mat):
    if not mat:
        return []
    if all(not isinstance(row, list) for row in mat):
        return [mat]  
    return mat 
  
def Mat_Triage(mat) -> bool:
    if mat == list[list[str]]:
        return True
    elif mat == list[str] and len(mat) == 4:
        normalize_matrix(mat)
        return True
    else:
        return False
    
def MultiplyMatrix(mat1:list[list],mat2: list[list]):
    Viable1 = Mat_Triage(mat1)
    Viable2 = Mat_Triage(mat2)
    if not (Viable1 and Viable2):
        print("SyntaxError:WRONGFORMAT. Change format to validate")
        return None
    mat1_d = {
        "row": len(mat1),
        "col": len(mat1[0])
        }
    mat2_d = {
        "row": len(mat2),
        "col":len(mat2[0])
        }
    print("checking viability for matrix multiplication...")
    if mat1_d["col"] == mat2_d["row"]:
        Multipliable: bool = True
    else:
        Multipliable: bool = False
    if Multipliable == False:
        result = print("RunTimeError: NONMULTIPLIABLE. Cannot multiply")
        return result
    else:
        print("multiplying matrices")
        result = [[0 for _ in range(mat2_d["col"])] for _ in range(mat1_d["row"])]
        for i in range(mat1_d["row"]):
            for j in range(mat2_d["col"]):
                for k in range(mat1_d["col"]):
                    result[i][j] += int(mat1[i][k]) * int(mat2[k][j])
        return result
    
def ListToMatrix(ls: list[str]) -> list[list[list[str]]]:
        PreMatrix = [ls[i:i+4] for i in range(0,len(ls),4)]
        Full = [PreMatrix[x:x+4] for x in range(0,len(PreMatrix),4)]
        return Full

def MixCol(ls: list[list[list[str]]]):
    Product = []
    for a in range(len(ls)):

if __name__ == "__main__":
    A = MultiplyMatrix(list1[0], list1[1])
    print(A)

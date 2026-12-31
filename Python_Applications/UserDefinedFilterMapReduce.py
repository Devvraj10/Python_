from functools import reduce
def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No + 1

def Addition(A,B):
    return A + B

def filterX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if (Ret == True):
            Result.append(no)

    return Result
    

def mapX(Task, Elements):
    Result = []

    for no in Elements:
        ret = Task(no)
        Result.aappend(ret)

    return Result

def reduceX(Task, Elements):
    Ret = 0 

    for no in Elements:
        Ret = Task(Ret, no)

    return Ret


def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    print("Input Data : 0", Data)

    FData = list(filterX(CheckEven , Data))

    print("Data After Filter : ",FData)

    MData = list(mapX(Increment , FData))

    print("Data After ", MData)

    RData = reduceX(Addition, Data)

    print("Data After Reduce", RData)

if "__name__" == "__main__":
    main()
    
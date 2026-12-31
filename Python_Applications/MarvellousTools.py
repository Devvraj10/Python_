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


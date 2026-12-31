#python demo.py --h
#python demo.py --u


import sys

def main():
    if(len(sys.argv) == 1):
        print("Unable to Proceed")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation script")
        return

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("For Division Enter Two Numbers Seperated by Space")
            print(f"Example : python {sys.argv[0]} 21 7")
            return 
        
        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Usage : python {sys.argv[0]} 21 7")
            print("first argument : Any Integer")
            print("second argument : Any Integer")
            return
        
        else:
            print("Invalid Flag : use either --h or --u")
            return

    if(len(sys.argv) !=3):
        print("Invalid no of arguments")
        return

    print("-"*41)
    print("----- Marvellous Automation System -----")
    print("-"*41)

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is :",Ans)

    print("-"*41)
    print("------------- Thank You ------------")
    print("-"*41)
    

if __name__ == "__main__":
    main()
def Display(*No):   # variable no. of arg
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(11,90.78,"Pune",True)

if __name__ == "__main__":
    main()
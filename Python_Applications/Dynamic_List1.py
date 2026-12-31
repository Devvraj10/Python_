def main():
    Data = []
    
    Size = int(input("Enter Number of Elements :"))
   
    print("Please eneter the Element")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User Entered Data :",Data)

if __name__== "__main__":
    main()
    
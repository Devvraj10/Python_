# pyrefly: ignore[missing-import]
import MarvellousList
def main():
    Data = []

    Size = int(input("Eneter Number Of Element :"))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = MarvellousList.Summation(Data)

    print("Summation is ", Answer)  

if __name__ == "__main__":
    main()
    
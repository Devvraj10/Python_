import time

def sumEven(No):
    Sum = 0

    for i in range(2,No,2):
        Sum = Sum + i
        

    print("Sum of even elements :",Sum)

def sumOdd(No):
    Sum = 0

    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements :",Sum)


def main():
    start_time = time.perf_counter()

    sumEven(90000000)
    sumOdd(90000000)

    end_time = time.perf_counter()

    print(f"Time Required :  {end_time-start_time:.4f}")

    if __name__ == "__main__":
        main()
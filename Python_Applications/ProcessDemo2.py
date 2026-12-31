import os

def Demo():
    print("PID : ",os.getpid())

print("Parents PID is : ",os.getppid())
Demo()
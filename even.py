a=int(input("please enter a number"))
if a <0:
    print("please enter a valid integer")
elif a % 2 == 0:
    print(f"{a} is even number")
else:
    print(f"{a} is odd number")
    
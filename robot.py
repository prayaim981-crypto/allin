# n=int(input("please enter a emergency stop"))
# for robot in range(1,11):
#     if robot == n:
#         break
#     print(robot)
    
# username = input("Enter your username: ")
# password = input("Enter your password: ")
# while username !="prem" or password !="1111":
#      print("invalid username or password")
#      username = input("Enter your username: ")
#      password = input("Enter your password: ")
# print("congratulations! You have successfully logged in.")
# num=int(input("please enter a number "))
# sum=0
# while num!=0:
#     sum+=num
#     num=int(input("please enter a number "))
# print(f"the sum of all numbers is {sum}")
sum=0
while True:
    num=int(input("please enter a number "))
    if num==0:
        break
    else:
        sum+=num
print(f"the sum of all numbers is {sum}")

#Write a Python program using nested for loops to simulate a factory robotic system that places 5 products into each of 4 boxes and displays when each box is completed.
# for box in range(1, 5):
#    print(f"box {box} is being filled with products")
#    for product in range(1, 6):
#         print(f" product {product} into box {box}")
# print(f"Box {box} is completed!\n")   

# i=1
# n=int(input("please enter a number"))
# while i<=10:
#     print(f"{n}x{i}={n*i}")
#     i+=1

# set=[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# num=0
# while num<len(set):
#     print(set[num])
#     num+=1

# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100,)
# i=0
# x=36
# while i<len(nums):
#     if nums[i]==x:
#         print(f"x is at index {i}")
#         break
#     else:
#         print("finding....")
#     i+=1

# for box in range(1,6):
#     for product in range(1,5):
#         print(f"product{product} is being filled in box {box}")
# print(f"box is filled")


nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100,)
i=0
x=36
while i<len(nums):
    if nums[i]==x:
        print(i)
        break
    else:
        print("finding")
    i+=1
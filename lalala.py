#task 1
#Ask the user for two numbers as text input, convert both to
#integers and print their sum.
#num1= "8"
#num2 = "2"
#num3=int(num1)
#num4=int(num2)
#sum=num3+num4
#print("the sum of two numbers is",sum)



#task 2
#Take a float like 9.87 and print it as (a) a truncated int using int(), and (b) a rounded int using round() Compare the two results.

#num1= 9.87
#a=int(num1)
#b=round(num1)
#print(a)
#print(b)

#question 4
#Convert a list with duplicate numbers into a set, then back into a sorted list, and print the result.
#list1 = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
#set1 = set(list1)
#list2 = sorted(set1)
#print(list2)

#question 5
#Predict the output of bool("False")before running it, then check your answer. Explain in your own words why it gives that result.

# print(bool("False"))
# -> The value is true because the string is not empty. In Python, any 
# non-empty string is considered True when converted to a boolean, 
# regardless of its content.

for i in range(10):
    n=int(input("please enter a number roshanman"))
    if n%7==0:
        print(f"{n} is divisible by 7 mr roshanman shrestha newar")
        break
    print("wrong!!")
else:
    print("10 tries over you are failed ")
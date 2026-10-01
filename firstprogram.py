# 
""" 
"""
name="prem"
age=16
location="dillibazar"
# concate
print("my name is " +name+ "\tage is\t"+ str(age)+"\tlocation is\t"+location)
#f string
print(f"my name is {name} , age is {age} and location is {location}")
#format old version
print("my name is %s , age is %d and location is %s" %(name,age,location))
#format new version
print("my name is {} , age is {} and location is\t{}".format(name,age,location))
print(type(age))

num1=int(input("enter the number1"))
num2=int(input("enter the number2"))
num3=input("enter the number3")
num4=input("enter the number4")
sum=num1 + num2
sum1=num3 + num4
print(f"sum of sum1 and sum2 is {sum}\n sum of sum3 and sum4 is {sum1} and \n data type of sum is {type(sum)} and \n data type of sum1 is {type(sum1)}")

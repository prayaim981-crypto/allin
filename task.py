# 1. Ask the user for their full name and print it with the first
#  letter of each word capitalised, using a string method.

# name=input("Enter your name")
# print(name.title())

#2. Given a word, print it reversed using slicing.
# fruit="apple"
# print(fruit[::-1])

#3. Take a sentence typed by the user and use
#.count() to print how many times the letter "e" appears in it.

# sentence=(input("please type a sentence"))
# print(sentence.count("e"))

#4. Take a sentence and use.split()
# and .join() to print it with the words in reverse order.

# sentence=("hello guys how are you")
# print(sentence.split())
# s=sentence.split()
# s.reverse()
# print(" ".join(s))

#5. Ask the user for a word, then use slicing to check if it reads
#  the same forwards and backwards (a palindrome), 
# comparing the word to its reverse directly.

# word=input(" Enter a word")
# print(word == word[::-1])

# Use an f-string to print a formatted receipt line: 
# item name, quantity, and price, with the price shown to 2 decimal places.

items=("apple", "banana", "orange")
quantity=(2,3,4)
price=(1.50, 0.75, 2.00)
print(f"we have {items[0]} and its quantity is {quantity[0]} at Rs{price[0]} for each")
print(f"we have {items[1]} and its quantity is {quantity[1]} at Rs{price[1]} for each")
print(f"we have {items[2]} and its quantity is {quantity[2]} at Rs{price[2]} for each")

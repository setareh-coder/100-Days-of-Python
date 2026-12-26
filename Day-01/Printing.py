# print("Hello world!")
#
# print("Day 1 - Python Print Function")
# print("The function is declared like this:")
# print("print('what to pront')")
#
# print("Hello world!\nHello world!")
# print("Hello" + " Setareh")
#
# #Day 1-2 exercise
# #Fix the code below...
# print("Day 1 - String Manipulation")
# print("String Concatenation is done with the '+' sign.")
# print('e.g. print("Hello " + "world")')
# print("New lines can be created with a backslash and n.")
#
# # input() will get user input in console
# # Then print() will print the word "Hello " and the user input
# print("Hello " + input("What is your name?"))

# # day 1-3 exercise
# name = input("What is your name?")
# count =0
# for letter in name:
#     count += 1
#
# print(count)
# For calculating the number of characters in our string, we can use a function that is called len()too.
# print( len( input("What is your name? ") ) )
# this also equals to the code below that can be more understandable
# name = input("What is your name? ")
# length = len(name)
# print(length)

# exercise 1-4 variables
# a = input("a : ")
# b = input("b : ")
# # ----------------------
# temp = a
# a = b
# b = temp
# # ----------------------
# print("a : "+ a)
# print("b : "+ b)

print("Welcome to the Band Name Generator.")
city = input("What's name of the city you grew up in?\n")
pet_name = input("What's your pet's name?\n")
print("Your band name could be "+ city + " " +pet_name)
#Day 2 - Data types
# including = string , integer , float , boolean
# text = "Hello"
# print(text[4]) # equals to = print(text[-1])

# print(123_234 + 324_125)
# print(type(123))
# print(str(70) + str(100))
# print(120 + float("23"))
# day 2-1 exercise
# two_digit_number = input("Type a two digit number : ")
# char1 = two_digit_number[0]
# char2 = two_digit_number[1]
#
# result = int(char1) + int(char2)
# print(result)

# CALCULATING MBI
# height = float(input("enter your height in m : "))
# weight = float(input("enter your weight in kg : "))
# MBI = weight / (height ** 2)
# print(int(MBI))
# f-string
# height = 1.8
# isWinning = True
# print(f"your height is {height} , your winning is {isWinning}.")
# print(8/3) #float
# print(8//3) #integer
# print(round(2.777777, 3)) #rounding the number

# Day 2-3 exercise - Your life in weeks (if we are lucky to live 90 years.)
# age = input("What is your current age? ")
# age = int(age)
# years = 90 - age
# weeks = 52 * years
# months = 12 * years
# days = 365 * years
# message = f"You have {days} days, {weeks} weeks, and {months} months left."
# print(message)

# project
print("Welcome to the tip calculator.")
bill = float(input("What was the total bill? $"))
percentage = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
percentage /= 100
percentage += 1
final_bill = bill * percentage
people_count = int(input("How many people to split the bill? "))
# money = round(final_bill / people_count, 2 )
money = "{:.2f}".format(final_bill / people_count)
print(f"Each person should pay: ${money}")




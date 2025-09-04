# import math

# print("Hello world")
# print('Hello tech565')

# python variables
# stores data # variable names can be letters, numbers, and underscores

# creating variables

# name = "John"
# age = 30
# printing variables
# print(name)

# casting
#  casting force a variable to a certain type
# x = str(3)
# y  = int(2)

# print(y)

# # get the type
# print (type(y))

# Case sensitive
# a = "Hello";
# A = "Hello tech565"

# A will not overwrite a

# variable names
# a variable name  can have a short name ( like x and y) or more descriptive name (age, name, full_name, etc)

# legal variable names:
# myvar = "John";
# my_var = "John";
# _my_var = "John";
# myVar = "John";
# MYVAR = "John";
# myvar2 = "John";


# illegal variable names:
# 2myvar = "John";  # cannot start with a number
# my-var = "John";  # cannot contain hyphens
# my var = "John";  # cannot contain spaces

# Multi words variable names

# camel case
# myVariableName = "John"

# # Pascal case
# MyVariableName = "John"

# # snake case
# my_variable_name = "John"


# assign multiple values
# many values to multiple variables
# x, y, z = "Orange", "Banana", "Cherry";
# print(y)

# one value to multiple variables
# x = y = z = "orange"
# print(z);

# Data types
# str - string(text)
# int - integer(number)
# float - decimal
# bool - Boolean( true/false)
# list - Collection of items

# strings
# "" or ''
# print("hello world")
# print ('hello world')

# name = "Ayo"
# print(name)

# Strings are array
# we can get a character at any position
# name = "Hello world"
# print(name[5]);

# string length
# a = "Hello world"
# print(len(a));

# check string
# check = "the is python dev lang"
# print("javascript" in check);

# modify strings
# upper case
# name = "blockchain & web3"
# print(name.upper())
# print(name.lower())
# remove whitespace
# print(name.strip())

# string Concatenation
# to combine two string using + operator
# a = "ayo"
# b = "mide"
# c = a + b
# print(c)

# first = "ayo"
# last = "loluwa"
# print(first + " " + last)

# string replacement
# text = " hello world "
# print (text.replace("h", "!"))

# Numbers in python
# int a whole number of either positive or negative

# x = 1
# y = 4779836986986926962962
# z = -4753535353

# float is a number either positive or neg, contain one or more decimals
# x = 1.76
# y = 1.6
# z = -3443.434

# complex - are written with a j as the imaginary part
# x = 3+6j
# y = 8j
# z = -5j
# a = 5
# b = 2
# print(a + b)
# print(a / b)
# print(a - b)
# print(a % b)
# print(a * b)

# import math in python
# built in modules
# square root
# print(math.sqrt(46))

# print (math.pow(2, 3))
# print(math.floor(3.9))
# print(math.ceil(3.1))
# print(math.fabs(-15))


# Data types conversion
# "5" to a number (5)
# (3.14) to an integer (3)
# (18) to a string ("18")

# types of conversion
# implicit conversion  python does it for you
# x = 5.4
# y = 2

# result = x + y
# print(result)

# convert str to int
# x = "50"
# y = int(x)
# print(y + 10)

# float to int
# price = 99.99
# whole = int(price)
# print(whole)

# int to string
# age = 25
# print ("i am " + str(age) + " years old ")

# str to float
# num = "3.14"
# pi = float(num)
# print(pi + 1)

# boolean to int
# print(int(True))
# print(int(False))

# Getting user input
# input() - to ask the user to type something
# variable = input("any text")

# name = input("What is your name? ")
# print ("Hello", name)

# age = input("Enter your age: ")
# new_age = int(age) + 1
# print("Next year, you will be", new_age)

# add two numbers

# full name greeting
# first = input("First name: ")
# last = input("Last name: ")
# print("Welcome, ", first + " " + last)

# ask a user to enter their name and age then print a message

# lets build a simple word replacer program
# Goal :
#     * Ask the user to input a sentence
#     * Ask for the word to change
#     * Ask for the word to replace it with
#     * Replace the word and show the new sentence

# step 1  ask user for a sentence
# sentence = input("Enter a sentence")

# step 2 ask which word to change
# word_to_change = input("Which word would you like to replace? ")

# step 3 ask for what to replace it with
# replacement_word = input("Replace it with: ")

# step 4 replace the word in the sentence
# new_sentence = sentence.replace(word_to_change, replacement_word)

# step 5 show the result
# print("Updated sentence:", new_sentence)


# Assignment 1
# Capitalize a word in a Sentence
# Task - ask the user to enter a sentence. Ask them to enter a word to capitalize. Replace the word with its capitalized version and how the result

# Assignment 2
# Replace two words
# ask the user for a sentence. then ask them to replace two different words- one at a time and show the new sentence

# Assignment 3
# Word replacement with count message
# ask the user to enter a sentence and replace a word, after replacing, also show how many times that word was replaced

# why are list important?
# * multiple user records
# * logs of user activities
# * form input data

# syntax
# my_list = [item1, item2, item3, item4]

# creating and accessing a list
# fruits = ["apple", "banana", "cherry", "date"]
# print(fruits);

#  modifying items in a list
# fruits[1] = "mango"  # Accessing the second item
# print(fruits);

# to add to the end of the list
# fruits.append("orange")  # Adding a new item
# print(fruits);

# add at specific index position
# fruits.insert(2, "kiwi")  # Inserting at index 2
# print(fruits);

# # remove  by value
# fruits.remove("orange")
# print(fruits);

# remove the last item
# fruits.pop()
# print(fruits);

# count items in a list
# print(len(fruits));


# Looping through a list
# # syntx

# for item in list_name:
#     do something with item

# names = ["john", "mary", "debby", "ay", "mike"]

# for name in names:
#     print(name);

# print with a custom message
# tasks = ["cook", "wash", "study"]
# for task in tasks:
#     print(f"Today, i need to {task}")

# to mark a task as done
# todo = ["clean Room", "read book", "practice python coding"]

# for job in todo:
#     print(f"{job} 💪🏆🎉 Done")

# using range() with for loop + list index
# names = ["ada", "bola", "ay", "mike"]

# for name in range(len(names)):
#     print(f"{name + 1}. {names[name]}")

#     len(names) is 4
#     range(4) is 0,1,2,3,

# range()
# it produce a sequence of number that can loop through one by one
# syntax
# range(stop)
# range(start, stop)
# range(start, stop, step)

# range stop - start from 0
# for i in range(5):
#     print(1)
# range (5) means 0,1,2,3,4 (but not 5)
# range (start, stop)

# for i in range(2, 6):
#  print(i)

#  range (start, stop, step)
# for i in range(1, 10, 2):
#     print(i)


# filter items based on condition
# marks = [75, 50, 79, 36, 90, 62]

# for mark in marks:
#      if mark >= 60:
#          print(f"Passed with {mark}")

# create a to-do list for the day and lets manage it

# step 1
# create an empty list
# tasks = []

# step 2- add tasks using append()
# tasks.append("clean room")
# tasks.append("read book")
# tasks.append("practice python coding")


# remove a task
# tasks.remove("read book")
# tasks.remove("go to the gym")

# display task
# print("Today's tasks:")
# for task in tasks:
#     print(f"- {task}")


# classwork
# 1. create a list called books with 5 books titles
# 2. add one more book to the list
# 3. remove a book from the list
# 4. display the list of books using for loop
# 5. show the total number of books in the list using len()


#  what is tuple?
#  a tuple is a collection of items that are ordered and immutable.

# syntax
# my_tuple = (item1, item2, item3, item4)

# tuple with diffrent data types
# my_tuple = ("apple", 42, 3.14, True)

# accessing items in tuple
# my_tuple = ("apple", "banana", "cherry")

# print(my_tuple[1]) # Accessing the second item

# why tuples are immutable
# names = ("john", "mary", "debby", "ay", "mike")
# names[1]  = "jane"
# print(names)


# tuple methods
# count - how many times an item appears in the tuple
# numbers = (1, 2, 3, 2, 4, 2)

# print(numbers.count(2))

# index - find the pposition of an item in the tuple

# colors = ("red", "green", "blue", "yellow")
# print(colors.index("blue"))  # Output: 2 (index of "blue")

# looping through a turple
# animals = ("cat", "dog", "bird", "fish")

# for animal in animals:
#     print(animal)

# unpacking tuple
# person = ("John", 30, "Engineer")
# name, age, occupation = person
# print(f"Name: {name}, Age: {age}, Occupation: {occupation}")

# tuple unpacking allows you to assign values from a tuple to variables directly.

# student report card (Read-only)

# students = (
#     ("john", "Doe", 85, "A"),
#     ("mary", "Smith", 92, "A+"),
#     ("debby", "Johnson", 78, "B"),
#     ("ay", "Williams", 88, "A"),
#     ("mike", "Brown", 75, "B-")
# )
# Displaying student report card
# print("Student Report Card:")
# for student in students:
#     first_name, last_name, score, grade = student
#     print(f"Name: {first_name} {last_name}, Score: {score}, Grade: {grade}")


# classwork
# create a tuple with your name,age, and country. the print each of them using unpacking


# what is a set?
# a collection of unique items that are unordered and no duplicate are allowed

# syntax
# my_set = {item1, item2, item3, item4}


# auto remove duplicate
# fruits = {"apple", "banana", "cherry", "apple"}
# print(fruits)

# create a set from a list
# fruits_list = ["apple", "banana", "cherry", "apple"]
# fruits_set = set(fruits_list)
# print(fruits_set)

# set methods
# add() - add item
# fruits = {"apple", "banana", "cherry", "date", "fig", "grape"}
# fruits.add("orange")

# remove - remove an item
# fruits.remove("banana")
# print(fruits)

# clear - remove all items from the set
# fruits.clear()
# print(fruits)

# pop- remove a random item
# fruits.pop()
# print(fruits)

# update - add item from another set
# a = {"apple", "banana", "cherry"}
# b = {"date", "fig", "grape", "apple"}
# a.update(b)
# print(a)


# set operation
# union - combine two sets
# a = {1, 2, 3}
# b = {3, 4, 5}
# print(a.union(b));

# intersection - find common items in two sets
# print(a.intersection(b))

# difference - find items in set a that are not in set b
# print(a.difference(b))

# symmetric_difference - find items that are in either set a or set b but not both
# print(a.symmetric_difference(b))

# unique attendees tracker
# you are a teacher, student attend your python class on diff days:
# you want to track student, know who came both days, know who didn't come today but came before

# registered_users = {"john", "mary", "debby", "ay", "mike"}
# new_users = {"john", "mary", "debby", "ay", "mike", "jane", "peter"}

# # update the set (ignore duplicate)
# registered_users.update(new_users)
# print("Updated Users:", registered_users)

# # remove someone who didn't come today
# registered_users.discard("mike")
# print("After Cancellation:", registered_users)

# # check if mike is registered
# if "mary" in registered_users:
#     print("mary is still registered.")


# Assignment 1 on set
# Create a program to manage your favorite books using a set.
#  Instructions:
# Create a set called favorite_books with 3 book names.
# Add a new book using add()
# Add multiple books using update()
# Remove one book using remove()
# Try removing a book that might not exist using discard()
# Use a loop to print each book with the message:
# "I love reading <book name>"

# Assignment 2 on tuple
#  Tuple with Mixed Data
#  Objective: Unpack and access items in a tuple with different data types.

# Instructions:
# Create a tuple: person = ("Ada", 23, "Nigeria", 1.65)
# Unpack the tuple into variables: name, age, country, height
# Print a sentence like: "My name is Ada, I am 23 years old from Nigeria, and my height is 1.65 meters."

# Assignment 3 on list
# Create a list called students with the names of 4 students.
# Add a new student at the end of the list using .append().
# Add another student at the second position using .insert().
# Remove one student from the list using .remove().
# Sort the list in alphabetical order using .sort().
# Print out each student name using a for loop.
# Show the total number of students using len().


# Python Dictionaries
# A dictionary in Python is a collection of key-value pairs. It is unordered,
# mutable (can be changed), and indexed by keys (not numbers like lists).
# Syntax:
# my_dict = {
#     "key1": "value1",
#     "key2": "value2",
#     "key3": "value3"
# }


# student = {
#     "name": "ayo",
#     "age": 12,
#     "grade": "A",
#     "subjects": ["math", "english", "science"],
#     "is_enrolled": True
# }

# Accessing values

# print(student["name"]);
# print(student["age"]);
# print(student["grade"])
# print(student["subjects"]);
# print(student["is_enrolled"]);


# Adding a new key-value pair
# student["gender"] = "male"
# print(student);


# updating existing  value
# student["age"] = 50
# print(student)

# removing a key value pair
# del student["is_enrolled"]
# print(student)

# using get()
# print(student.get("subjects"))

# looping through a dictionary
# for key in student:
# print(f"{key}: {student[key]}")


# examples
# create a empty dictionary
# student =  {}

# collect user input and store them in dictionary
# student["name"] = input("Enter your name: ")
# student["age"] = int(input("Enter your age: "))
# student["grade"] = input("Enter your grade: ")
# student["class"] = input("Enter your class: ")
# student["is_enrolled"] = input("Are you enrolled? (yes/no): ").lower() == "yes"

# print the dictionary
# print("\n -- student information --")
# for key, values  in student.items():
#     print(f"{key}:")

# simple classwork
# create a dictionary to collect details  about a product from the user
# * product name
# * price
# * quantity
# * in Stock (yes/no)

# then print all the details

# python operators
# Operators are symbols that perform operations on variables and values.
# Arithmetic Operators - arithmetic operations like addition, subtraction, multiplication, etc.
# Assignment Operators - Assignment operators assign values to variables.
# Comparison Operators - Comparison operators compare two values and return a boolean result.
# Logical Operators - Logical operators combine conditional statements.
# Identity Operators -  Identity operators check if two variables point to the same object.
# Membership Operators - Membership operators check if a value is present in a sequence (like a list or string).


# Arithmetic Operators
# number1 = int(input("Enter first number: "))
# number2 = int(input("Enter second number: "))

# print("Addition:", number1 + number2)  # Addition
# print("Subtraction:", number1 - number2)  # Subtraction
# print("Multiplication:", number1 * number2)  # Multiplication
# print("Division:", number1 / number2)  # Division
# print("Modulus:", number1 % number2)  # Modulus
# print("Exponentiation:", number1 ** number2)  # Exponentiation
# print("Floor Division:", number1 // number2)  # Floor Division

# print(7 // 3)

# assignment operators


# score = int(input("Enter your score"))
# score -= 10
# print("New score:", score)


# score = score + 10


# comparison operators

# age checker for voting
# age = int(input("Enter your age: "))
# if  age == 18:
#     print("You are eligible to vote.")
# else:
#     print("You are not eligible to vote.")

# logical operators
#  and - true if both value  are True
# or - true if at least one value is True
# not - true if the value is False


# username = input("Enter your username: ")
# password = input("Enter your password: ")

# if username == "ayo" and password == "1234":
#     print("Login successful!")
# else:
#     print("Login failed. Please check your username and password.")

# membership operators
# in - true
# not in - true

# word checker
# word = input("Enter a word: ")
# if   "python" not in word:
#     print("can't be found")
# else:
#     print("found it")

# identity operators- check if two variables point to the same object
# is - same object
# is not - not the same object

# x = [1, 2, 3]
# y = x
# z = [1, 2, 3]

# print(x is y)

# python if else statement is used to execute a block of code based on a condition.
# syntax
# if condition
# do something
# elif another condition
# do something else
# else
# do something different

# age = int(input("Enter your age: "))
# if age >=20:
#     print("You are an adult.")
# elif age >=10:
#     print("You are a teenager.")
# else:
#     print("You are a child.")
# weather = input("Enter the weather (sunny, rainy, snowy): ").lower()

# if weather == "sunny":
#     print("Wear sunglasses and sunscreen.")
# elif weather == "rainy":
#     print("Take an umbrella and wear a raincoat.")
# elif weather == "snowy":
#     print("Wear warm clothes and boots.")
# else:
#     print("Dress appropriately for the weather.")


# and , or , not

# age = 25
# country = "Nigeria"

# if age >=18 and country == "France":
#     print("You are eligible to vote in Nigeria.")
# else:
#     print("You are not eligible to vote in Nigeria.")

# ask user for their age
# if age is below 18 print "minor"
# if age is between 18 and 60 print "adult"
# if age is above 80 print "senior man"

# bank withdrawal checker
# balance = 5000
# withdrawal_amount = int(input("Enter the amount to withdraw: "))

# if withdrawal_amount > balance:
#     print("Insufficient funds.")
# elif withdrawal_amount <= 0:
#     print("Invalid withdrawal amount.")
# else:
#     balance -= withdrawal_amount
#     print(f"Withdrawal successful! New balance: {balance}")


# ASSIGNMENT 1
# Create a Python program that:
# Asks for student name
# Asks for score (0–100)
# Assigns the grade:
# A = 90–100
# B = 80–89
# C = 70–79
# D = 60–69
# E = 50–59
# F = 0–49

# name = input("Enter student name: ")
# score = int(input("Enter score (0-100): "))

# if score >= 90 and score <= 100:
#     grade = "A"
# elif score >= 80 and score < 90:
#     grade = "B"
# elif score >= 70 and score < 80:
#     grade = "C"
# elif score >= 60 and score < 70:
#     grade = "D"
# elif score >= 50 and score < 60:
#     grade = "E"
# elif score >= 0 and score < 50:
#     grade = "F"
# else:
#     grade = "Invalid score"
# print(f"Student Name: {name}, Score: {score}, Grade: {grade}")


# ASSIGNMENT2
# Create a Python program that:
# Accepts the current temperature as input.
# Checks the temperature and gives an alert:
# 🌡️ Above 40°C – “🔥 Heat Alert! Stay hydrated.”
# ❄️ Below 10°C – “❄ Cold Alert! Wear warm clothes.”
# ✅ 10°C – 40°C – “👌 Normal temperature.”


# PYTHON 2D LIST
# A 2D list is a list of lists, where each inner list represents a row in a table or matrix.
# Syntax:
# my_2d_list = [
#     [item1, item2, item3],
#     [item4, item5, item6],
#     [item7, item8, item9]
# ]

# example 1
student_scores = [
    [23, 56, 78, 45, 65],
    [85, 90, 78, 88, 92],
    [45, 67, 89, 90, 76],
    [56, 78, 90, 65, 80],
]

# access a specific element
# print(student_scores[1][4]) # Accessing the second row, fifth column (92) 

# modify by changing a value 
# student_scores[1][1] = 100
# print(student_scores)

# adding a new row 
# student_scores.append([88, 92, 95, 90, 85])
# print(student_scores)

 # looping through a 2D lis
# for row in student_scores: # looping through each list ( each student's scores)
#     for score in row: # looping through each score in that students list
#         print(score, end=" ")
#     print()  # Print a new line after each row
    
# removing row pr column 
# removing a row
# del student_scores[0]  # Remove the first row
# print("After removing first row:")
# for row in student_scores:
#     print(row)

# removing a column
# for row in student_scores:
#     del row[0]  # Remove the first column from each row
#     print(row)

# student score table 
# students = [
#     ["Ayo", 85, 90, 78],
#     ["Mary", 92, 88, 95],
#     ["Debby", 76, 85, 80],
# ]

# for student in students:
#     name = student[0]
#     scores = student[1:]
#     avg_score = sum(scores) / len(scores)
#     print(f"Student: {name}, Scores: {scores}, Average Score: {avg_score:.2f}")






# student average score calculator 

# let user enter: 
    # student names 
    # 3 subject scores for each student 
    # store the data in 2D list 
    # calculate each student's average 
    # display the result clearly  

    
# students = [] # create empty 2D list to hold student data

# num_students = int(input("How many  student do want to enter?: "))

# for i in range(num_students):
#     print(f"\nEntering data for student {i + 1}:")
    
#     name = input("Enter student name: ")
#     score1 = int(input("Enter score for subject 1: "))
#     score2 = int(input("Enter score for subject 2: "))
#     score3 = int(input("Enter score for subject 3: "))
    
#     students.append([name, score1, score2, score3])  # Add student data as a new row in the 2D list

# for student in students:
#     name = student[0] # first item is name 
#     scores = student[1:]  # remaining items are scores  
#     avg_score = sum(scores) / len(scores)  # Calculate average score
#     print(f"Student: {name}, Scores: {scores}, Average Score: {avg_score:.2f}")  # Display result
        
    #  Assignment 1
    #  Using 2Dlist    
#You will write a Python app that:
# Accepts a student’s name
# Collects 3 subject scores
# Calculates the final average score
# Assigns a grade (A–F)
# Displays the student’s name, scores, average, and grade


# PYTHON WHILE LOOP 
# A while loop repeatedly executes a block of code as long as a specified condition is true.
# Syntax:
# while condition:
#     # Code to execute
        
# example count from 1-5 
# count = 1

# while count <=5:
#     print("Count is:", count)
#     count += 1
    
    # break statement 
# break statement is used to exit a loop prematurely when a certain condition is met.

# count = 1
# while count <=5:
#     print("Count is:", count)
#     if count == 3:
#         break
#     count += 1
    
    # continue statement 
# continue statement is used to skip the current iteration of a loop and move to the next iteration.

# count = 0
# while count < 5:
#     count += 1
#     if count == 3:
#      continue
#     print(count)

# else statement with while loop 
# The else block after a while loop executes when the loop condition becomes false, but not when the loop is exited with a break statement.
# count = 1
# while count <= 3:
#     print("Count is:", count)
#     count += 1
# else:
#     print("Loop ended. Count is now greater than 3.")


# ask for password until its correct ( while + input + break)  
    
# while True:
#     password = input("Enter your password: ")
#     if password == "ayomide":
#         print("Access granted!")
#         break
#     else:
#         print("Incorrect password. Try again.")

# number guessing game (while + input + break) 
# secret_number = 5
# attempts = 0

# while attempts < 3:
#     guess = int(input("Guess the secret number (1-10): "))
#     attempts += 1
    
#     if guess == secret_number:
#         print("Congratulations! You guessed the number.")
#         break
#     else:
#         print("Wrong guess. Try again.")
# else: 
#     print("Sorry, you've used all your attempts. The secret number was:", secret_number)

# username and password login system (while + break + else) 
# ask for a username and password 
# if they match the stored values, login is successful 
# after 3 failed tries, lock the user out.


# stored_username = "admin"
# stored_password = "12345"
# attempts = 0


# while attempts < 3:
#     username = input("Enter your username: ")
#     password = input("Enter your password: ")
    
#     if username == stored_username and password == stored_password:
#         print ("✅Login successful!")
#         break
#     else:
#         print("❌Incorrect username or password. Try again.")
# else:
#     print("🚫Too many failed attempts. You are locked out.")
    
    # Assignment2
    # Quiz with 3 Attempts per Question (while, break, else) 
#     👇 Problem:
# User is asked a question.
# They get 3 chances to answer correctly.
# If they get it right, stop with break.
# If they use all 3 chances, use else to reveal the answer.

#  Assignment3
# Build a Simple Username Collector 
# Rules:
# Collect 4 valid usernames.
# Usernames must be at least 4 characters.
# Skip short usernames with continue.
# If user types "cancel", end the session with break.
# If all 4 are collected, show “All usernames saved.” using else.

# PYTHON FUNCTION 
# A function is a reusable block of code that performs a specific task.
# Functions help organize code, improve readability, and avoid repetition.

# syntax 
# def function_name:
#     # block of code
    
# function_name()  # Call the function to execute it

# example 1 
# def greet(name):
#     print(f"Hello, {name} welcome to Python programming!")
# # Call the function
# greet("mike")

# parameters and arguments 
# parameters are variables defined in the function signature, while arguments are the values passed to those parameters when calling the function. 

# return statement 
# A return statement is used to send a value back from a function to the caller.
#  return ends the function early 
# send a result/value back to where the function was called 

# def greet():
#     return "Hello, welcome to Python programming!"

# # message = greet()  # Call the function and store the returned value
# # print(message)  # Output: Hello, welcome to Python programming!
# print(greet())  # Directly print the returned value


# def add(a, b):
#     return a + b

# # result = add(5, 3)
# # print(result)

# print(add(10, 20))  # Output: 30 


# what is *args and **kwargs ?
# *args allows a function to accept a variable number of positional arguments.
# **kwargs allows a function to accept a variable number of keyword arguments.

# * agrs - let you to pass any number of unnamed items

# def add_all(*args):
#     return sum(args)

# print(add_all(2, 3))
# print(add_all(7, 9, 4, 3))

# def greet_people(*args):
#     for name in args:
#         print(f"Hello, {name}!")
        
# greet_people("Ayo", "Mary", "Debby", "Mike")
# **kwargs - let you to pass any number of named items 
# def describe_person(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# describe_person(name="Ayo", age=25, country="Nigeria", occupation="Developer")
# # describe_person(name="Ayo", age=25, country="Nigeria", occupation="Developer")    

# function scope 
# Scope refers to the visibility and lifetime of variables in a program.
# Global scope - variables defined outside any function are accessible anywhere in the code.

# notice = "Meeting at 5 pm" #global var


# def announce():
#     print(notice)
    
# announce()
# print(notice)
# Local scope - variables defined inside a function are only accessible within that function.   

# def greet():
#     message = "Hello, welcome to Python local scope!"
#     print(message)    
    
# greet()


# modifying global variables inside function 
# count = 0 

# def increases():
#     global count  # Declare count as a global variable
#     count = count + 1
#     print(count)
    
# increases()

# ask for users name 
# create a local message using name 
# print message 
# call the function 

# def greet_user():
#     # step 1 
#     name = input("Enter your name: ") 
#     # step 2
#     message = f"Hello, {name}! Welcome to Python programming."
    
#     # step 3 
#     print(message)
    
# # step 4
# greet_user()  # Call the function to execute it

# greetings = "Hello, welcome to Python programming!"

# def show_greetings():
#     print(greetings)
    
# show_greetings()

# building a simple banking backend 
# Has one global account balance shared across the whole program.
# Lets you deposit and withdraw money from that balance.  
# Makes sure both deposit() and withdraw() functions update the same account, not separate ones.

# step 1 - create a global variable for account balance 
# balance = 0

# def deposit():
#     global balance #needed because we want to modify the global balance variable
#     amount = float(input("Enter amount to deposit: "))
#     balance += amount
#     print(f"Deposited: {amount}. New balance: {balance}")
    
# def withdraw():
#     global balance  # needed because we want to modify the global balance variable
#     amount = float(input("Enter amount to withdraw: "))
#     if amount <= balance:
#         balance -= amount
#         print(f"Withdrew: {amount}. New balance: {balance}")
#     else: 
#         print("Insufficient funds for withdrawal.")
        
# deposit()
# withdraw()
# print(f"Final account balance: {balance}")

# classwork - Counting logins
# Has a global counter login_count to store how many times users have logged in.
# Every time the login() function runs, it:
# Asks the user for a username and password (like a login form).
# Prints a welcome message.
# Increases the global login_count by 1.
# At the end, we can check the total number of logins so far. 

# assignment 
# You are building a backend program for a school to monitor the total number of students present in a day. The program should:
# Use a global variable to store the attendance count.
# Allow adding students to the attendance list when they arrive.
# Allow removing students from the count if they were marked present by mistake.
# Display the final total attendance at the end of the day.


# Mini Project - simple student registration system 
# register student (add to a list) 
# display all student 
# use global scope, local scope and functions 

# step 1 - global list to store student names 
students = []

# step 2 - function to register a student and add a student to the global list
# def register_student(name): 
#     global students  # Declare students as a global variable
#     students.append(name) # Add the student name to the global list
#     print(f"Student '{name}' registered successfully!")
    
# # step - 3 - function to display all registered students 
# def display_students():
#     if students:
#         print("\n Registered Students:")
#         for student in students:
#             print(f"- {student}")
#     else: 
#         print("\n No students registered yet.")
        
# def main():
#     while True:
#         print("\n--- Student Registration System ---")
#         print("1. Register Student")
#         print("2. Display Students")
#         print("3. Exit")
        
#         choice =  input("Enter your choice (1-3): ")
        
#         if choice == "1":
#             name = input("Enter student name: ")
#             register_student(name)
#         elif choice == "2":
#             display_students()
#         else:
#             print("Exiting the system. Goodbye!")
#             break
# main() # Call the main function to start the program



# Mini Project - simple student registration system 
# register student (add name, age. score to a 2D list) 
# display all student 
# use global scope, local scope and functions 
# students = []

# def register_student():
#     global students
    
#     # local variables (local scope )
#     name = input("Enter student name: ")
#     age = int(input("Enter student age: "))
#     score = float(input("Enter student score: "))
    
    
#     # store the student data in a 2D list
#     student_record = [name, age, score,]
#     students.append(student_record)  # Add the student record to the global list
#     print(f"Student '{name}' registered successfully!")


# def view_students():
#     if not students:
#         print("No students registered yet.")
#     else: 
#         print("\n Registered Students:")
#         for student in students:
#             name, age, score = student
#             print(f"Name: {name}, Age: {age}, Score: {score},")
            
# def main():
#     while True:
#         print("\n--- Student Registration System ---")
#         print("1. Register Student")
#         print("2. View Students")
#         print("3. Exit")
        
#         choice = input("Enter your choice (1-3): ")
        
#         if choice == "1":
#             register_student()
#         elif choice == "2":
#             view_students()
#         elif choice == "3":
#             print("Exiting the system. Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please try again.")


# main()

# create a Student Score Manager where:
# We can register students with name, age, and three subject scores.
# We can view all students with their average score.
# We will still use global scope, local scope, and functions.




# Gym attendance tracker 
# a gyn wants to track daily attendance.
# store the total in a global variable 
# add members when they come 
# and remove if they leave early 

# global variable for gym attendance 
# attendance_count = 0
# attendance_list = []  # List to store names of members who checked in

# def check_in():
#     global att   endance_count, attendance_count  # Declare attendance_count as a global variable
#     name = input("Enter member name to check in: ")
    
#     if name in attendance_list:
#         print(f"{name} is already checked in.")
#     else: 
#         attendance_count += 1  # Increment the global attendance count
#         attendance_list.append(name)
#     print(f"{name} checked in successfully! Total attendance: {attendance_count}")
    
# def check_out():
#     global attendance_count, attendance_list  # Declare attendance_count as a global variable
#     name = input("Enter member name to check out: ")
    
#     if name in  attendance_list:
#         attendance_count -= 1
#         attendance_list.remove(name)
#         print(f"{name} checked out successfully! Total attendance: {attendance_count}")
#     else:
#         print(f"{name} is not currently checked in")
        
        
# def show_attendance():
#         global attendance_list
#         if attendance_list:
#             print("\nCurrent Attendance List:")
#             for member in attendance_list:
#                 print(f"- {member}")
#         else:
#             print("\nNo members currently checked in.")
        
        
# check_in()
# check_in()
# show_attendance()
# check_out()
# show_attendance()

# 📚 Assignment1: Café Order Counter

# Scenario:
# A coffee shop wants a simple program to track how many orders have been placed in a day.
# The program should allow:
# Adding a new customer order.
# Cancelling an order if needed.
# Showing the total orders at any time.

# Assignment2: Hotel Room Booking System
# Scenario
# You are working for a hotel that needs a small backend system to track how many rooms are available. Every time a customer books a room, the available room count should decrease. If a customer cancels a booking, the room count should increase. The receptionist should also be able to check how many rooms are still available.

# Rules
# Use a global variable to store the total number of available rooms in the hotel.
# Create 3 functions:
# book_room() → Reduces available room count by 1 (only if rooms are available).
# cancel_booking() → Increases room count by 1.
# check_rooms() → Prints how many rooms are left.
# Prevent bookings if there are no rooms left.
# Make the system interactive with input() so the receptionist can choose what to do.

# output 
# Welcome to Hotel Room Booking System
# 1. Book a Room
# 2. Cancel Booking
# 3. Check Available Rooms
# 4. Exit
# Choose an option: 1
# Room booked! 9 rooms left.

# Choose an option: 3
# Currently, 9 room(s) are available.

# Choose an option: 2
# Booking cancelled. 10 rooms available now.

# Choose an option: 4
# Goodbye!

# What is OOP? 
# OOP stands for Object-Oriented Programming.
# It’s a way of writing code by thinking in terms of real-world objects.

# car - has properties (color, model, speed) 
# behaviors (drive, stop, honk). 

# in OOP 
# properties - Attributes( Variables inside a class) 
# Action - methods (Function inside a class)

# what is an object?
# An object is an instance of a class. 

# object is something that stores both 
# data(attribute) - like the car color
# behavior (method) - like the car driving 

# what is a class?
# A class is like a blueprint for creating objects.
# a house plan (class)- tells how to build a house 
# object - the actual house built from that plan

# attribute - variable inside the class - describe what the object has 

# method - function inside the class - describe what the object can do 

# what is _init_ method? 
# is special method that automatically runs when you create a new object from a class. 

# class House:
    
#     def __init__(self, color, rooms):
#         self.color = color
#         self.rooms = rooms

        
# # create objects(house)
# house1 = House("red", 3)

# print(house1.rooms)  import random  # Step 1: Import random module

# class Car:
#     def __init__(this, brand, color):
#         this.brand = brand
#         this.color = color
        
#     def __str__(self):
#         return f"{self.brand} car is {self.color}"
        
# create objects 
# car1 = Car("Toyota", "blue")
# print(car1)
# car1 = Car("Toyota", "blue")
# print(car1.brand)
# car2 = Car("Honda", "red")
# print(car2.color)

# _str_ () method 
# The __str__() method is a special method in Python that defines how an object should be represented as a string.


# class Dog: 
#     def __init__(self, name, breed, age, true):
#         self.name = name
#         self.breed = breed
#         self.age = age
#         self.is_vaccinated = true
        
#     def bark(self):
#         print (f"{self.name} says Woof Woof!")
    
    
#     def birthday(self):
#         self.age += 1
#         print (f"Happy birthday {self.name}! You are now {self.age} years old.")
    
# # create objects from the class  
# dog1 = Dog("Buddy", "Golden Retriever", 3, True)
# dog1.name = "Max"  # change the name attribute
# dog1.age = 4  # change the age attribute
# dog1.breed = "Labrador"  # change the breed attribute


# # use attribute 
# print(dog1.name) 
# print(dog1.age)
# del dog1.age

# # use method 
# dog1.bark()
# dog1.birthday()

# pass statement 
# a placeholder that does nothing 
        
# class Animal():
#     pass

# dog = Animal()
        

# classwork 

# instructions 
# Create a class Book that takes title and author when creating an object. 
# Create two books and print their titles. 
# Modify your Book class so when you print a book object, it shows: _string_() "Book: [title] by [author]"
# Add a method describe() in Book that prints: "[title] is written by [author]" 

# create a class called bankaccount
# it will have a init method that takes owner and balance 
# create a deposit method - add the deposit amount to account balance and print a message 
# create a withdraw method - check if the account has enough balance - if yes subtract the amount and print a success message. if no print insufficient fund message
# create two account objects 
# test methods 


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance
        
#     def deposit(self, amount):
#         self.balance += amount
#         print(f"{self.owner} deposited {amount}. New balance: {self.balance}")
        
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient Funds")
#         else:
#             self.balance -= amount
#             print(f"{self.owner} withdrew {amount}. New balance: {self.balance}")
        
# # create objects
# account1 = BankAccount("Ayo", 1000)
# account2 = BankAccount("Mary", 5000)
        
# # use methods 
# account1.deposit(500)
# account1.withdraw(200)
        
# account2.withdraw(6000)

# examples 
# The program should allow you to:
# Enter a student’s name and math score.
# Store them inside an object.
# Show the student’s details.

# class Student:
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score
        
#     def show_details(self):
#         print(f"Student Name: {self.name}, Math Score: {self.score}")
        

# # step 1 ask user for student details 
# student_name = input("Enter student name: ")
# student_score = int(input("Enter math score: "))

# # step 2 create student object 
# student1 = Student(student_name, student_score)

# # step 3 display details 
# student1.show_details()

# Instructions

# The program should:
# Ask user for a contact name and phone number.
# Store them inside a Contact object.
# Allow user to view details.


# inheritance 
# Inheritance is a way to create a new class based on an existing class.
# The new class (child class) inherits attributes and methods from the existing class (parent class).
# This helps to reuse code and create a hierarchy of classes.


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
        
#     def describe(self):
#         return f"{self.name} is {self.age} years old."
    
# class Employee(Person):
#     def __init__(self, name, age,  emp_id, salary=0):
#         super().__init__(name, age)  # Call the parent class constructor
#         self.emp_id = emp_id
#         self.salary = salary
        
#     def describe(self):
#             parent_desc = super().describe()
#             return f"{parent_desc} Employee ID: {self.emp_id}, Salary: {self.salary}"
        
# # create objects
# e = Employee("Ayo", 30, "E123", 50000)
# print(e.describe())

# Assignment1
# 🎯 Instructions:

# Create a class Student.
# Each student should have: name, age, math_score, english_score, science_score.
# Methods:

# average_score() → return average of the 3 scores.
# display_report() → print student’s name, age, and average score.
# Use input() to:
# Register multiple students.
# Print each student’s report card.
# 🔑 Hint:
# Store students in a list of objects.
# Use a loop to add multiple students.


# Assignment2
# Vehicle Inheritance

# Create a base class Vehicle with attributes brand and year.
# Add a method description() that prints "<brand> manufactured in <year>".
# Create subclasses Car and Motorcycle.
# Car should have an extra attribute doors, and Motorcycle should have an extra attribute type (e.g., “sports bike”).
# Override description() in both to include the new info.


# python modules 
# A module is a file containing Python code (functions, classes, variables) that can be reused in other Python programs.
# You can create your own modules or use built-in and third-party modules.

# types of modules 
# built-in modules - come with python
# third-party modules - created by the community
# custom modules - created by you

# import math 

# print(math.sqrt(16)) # using built-in module
# print(math.pi)
# print(math.factorial(5))
# print(math.pow(2, 3))


# import pyjokes 

# print(pyjokes.get_joke())  # using third-party module

# Create a dictionary to store users.


# If Signup → ask for username & password, then save it in the dictionary.
# If Login → ask for username & password, check if it matches dictionary.
# If correct → “Login Successful”.
# If wrong → “Invalid username or password”.

# what is json 
# JSON (JavaScript Object Notation) is a lightweight data interchange format that is easy for humans to read and write, and easy for machines to parse and generate. It is commonly used for storing and exchanging data between a server and a web application.
# JSON structure

# rules 
# data is in key-value pairs 
# key must be in double-quotes 
# value can be, string,int,float, boolean, array, object 
# {
#     "name": "Ayo",
#     "age": 25,
#     "is_student": true,
#     "courses": ["Math", "Science", "History"],
#     "address": {
#         "street": "123 Main St",
#         "city": "Lagos",
#         "country": "Nigeria"
#     }
# }

# two functions 
# json.dumps - convert python object - json string 
# json.loads - convert JSON string - python object


# python and JSON 



# student = {
#     "name": "Ayo",
#     "age": 34,
#     "is_student": False,
#     "courses": ["Math", "Science", "History"],
# }
# # convert to JSON string
# student_json = json.dumps(student)
# print(student_json)

# json_data = '{"name": "Ayo", "age": 34, "is_student": false, "courses": ["Math", "Science", "History"]}'

# studnt_dic = json.loads(json_data)

# print(studnt_dic)

# writting json to a file 

# student = {
#     "name": "Ayo",
#     "age": 34,
#     "is_student": False,
#     "courses": ["Math", "Science", "History"],
# }

# # save JSON to file 
# with open("student.json", "w") as file:
#     json.dump(student, file)
    
#     print('Data saved to student.json')

# # Access json file 
# with open("user.json", "r") as file:
#      data = json.load(file)
# # print the while file
# # print("Full data", data) 

# # access individual values 
# print("Name", data["name"])

# classwork1
# Create a Python dictionary that contains at least 3 students, each with:
# name (string)
# age (integer)
# courses (list of subjects)
# Use the json.dump() function to save this dictionary into a file called students.json.

# classwork 2
# Add a New Student
# Ask the user (with input()) to enter a new student’s name, age, and courses.
# Add this student to the dictionary.
# Save the updated dictionary back into students.json.








    








        

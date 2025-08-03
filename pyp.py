# poems = '''

# Twinkle Twinkle, Little Star
# How I wonder what you are
# Up above the world so high
# Like a diamond in the sky
# Twinkle Twinkle Little Star
# How I wonder what you are!
# Twinkle Twinkle, Little Star
# How I wonder what you are
# Up above the world so high
# Like a diamond in the sky
# Twinkle Twinkle Little Star
# How I wonder what you are!

# '''

# print(poems)

# import pyttsx3
# engine = pyttsx3.init()
# engine.say("hey there ")
# engine.runAndWait()


# import os
# directory_path = '/'
# contents = os.listdir(directory_path)
# for item in contents:
#     print(item)



# Chapter 2 

# x = 2
# y = 5

# print("The addition of x and y is", x+y)

# a = 27
# b = 5

# print("Remainder when a is divided by b is ", a%b)

# a = input("Enter the value of a: ")
# print(type(a))


# a = int(input("Enter Number1: "))
# b = int(input("Enter Number2: "))

# c = a > b

# print("a greater than b",c)

# a = int(input("Enter Number1: "))
# b = int(input("Enter Number2: "))

# c = (a+b)/2

# print("The Average of a and b is",c)


# n = int(input("Enter a Number: "))

# print(f"The Square of {n} is {n*n}")



#Chapter 3

# name = input("Enter your name: ")

# print(f"Good Afternoon {name}")


# letter = '''
#         Dear <|Name|>,
#         You are Shortlisted
#         <|Date|>
# '''

# print(letter.replace("<|Name|>","Rahul").replace("<|Date|>","11th June 2025"))


# name = "Harry is a good  coder"
# print(name.replace("  "," "))


# letter = "Dear Harry,\n\tThis Python Course is Awesome.\nThanks"

# print(letter)



# Chapter 4

# fruits = []

# f1 = input("Enter Fruit name: ")
# fruits.append(f1)
# f2 = input("Enter Fruit name: ")
# fruits.append(f2)
# f3 = input("Enter Fruit name: ")
# fruits.append(f3)
# f4 = input("Enter Fruit name: ")
# fruits.append(f4)
# f5 = input("Enter Fruit name: ")
# fruits.append(f5)
# f6 = input("Enter Fruit name: ")
# fruits.append(f6)

# print(fruits)


# studentsMarks = []

# s1 = int(input("Enter Marks: "))
# studentsMarks.append(s1)
# s2 = int(input("Enter Marks: "))
# studentsMarks.append(s2)
# s3 = int(input("Enter Marks: "))
# studentsMarks.append(s3)
# s4 = int(input("Enter Marks: "))
# studentsMarks.append(s4)
# s5 = int(input("Enter Marks: "))
# studentsMarks.append(s5)
# s6 = int(input("Enter Marks: "))
# studentsMarks.append(s6)

# studentsMarks.sort()

# print(studentsMarks)

# a = (1,2,True,"Harry",43.2,None)
# a[1] = 4
# print(a)


# a = [1, 2, 3, 4, 5]
# total = 0

# for i in range(len(a)):
#     total += a[i]

# print(total)


# a = (7,0,8,0,0,9)

# print(a.count(0))



# Chapter 5

# words = {
#     "Kurchi": "Chair",
#     "Chamcha": "Spoon",
#     "Pustak": "Book"
# }
# print(words)
# print(words["Pustak"])

# unique = set()

# n1 = int(input("Enter a Number: "))
# unique.add(n1)
# n2 = int(input("Enter a Number: "))
# unique.add(n2)
# n3 = int(input("Enter a Number: "))
# unique.add(n3)
# n4 = int(input("Enter a Number: "))
# unique.add(n4)
# n5 = int(input("Enter a Number: "))
# unique.add(n5)

# print(unique)


# sets = {1,2,3,4,18,"18"}
# print(sets)


# s = set()
# s.add(20)
# s.add("20")
# s.add(20.0)
# print(s)
# print(len(s))


# s = set()
# print(type(s))

students = {}

# name = input("Enter a Nume: ")
# subject = input("Enter Subject: ")
# students.update({name:subject})

# name = input("Enter a Nume: ")
# subject = input("Enter Subject: ")
# students.update({name:subject})

# name = input("Enter a Nume: ")
# subject = input("Enter Subject: ")
# students.update({name:subject})

# name = input("Enter a Nume: ")
# subject = input("Enter Subject: ")
# students.update({name:subject})

# print(students)


# Chapter 6

# a = int(input("Enter a Number: "))
# b = int(input("Enter a Number: "))
# c = int(input("Enter a Number: "))
# d = int(input("Enter a Number: "))

# if(a > b and a > c and a > d):
#     print(f"{a} is greater")
# elif(b > c and b > d and b > a):
#     print(f"{b} is greater")
# elif(c > a and c > b and c > d):
#     print(f"{c} is greater")
# else:
#     print(f"{d} is greater")


# c = int(input("Enter Marks: "))
# cpp = int(input("Enter Marks: "))
# python = int(input("Enter Marks: "))

# totalMarks = c + cpp + python
# percentage = ((c+cpp+python)/300)*100

# if(percentage < 40 or c < 33 or cpp < 33 or python < 33):
#     print("Fail")
# else:
#     print("Pass")

# print(totalMarks)
# print(percentage)

# msg1 = "Make a lot of money"
# msg2 = "buy now"
# msg3 = "subscribe this"
# msg4 = "click this"

# message = input("Enter your comment: ")

# if(msg1 in message or msg1 in message or msg3 in message or msg4 in message):
#     print("Spam")
# else:
#     print("Not a spam")



# username = input("Enter a Username: ")

# if(len(username) < 10):
#     print("username characters should be greater than 10")
# else:
#     print("username accepted")


# l = ["Rahul", "Rohan", "Sonam", "Ponam"]

# name = input("Enter your name: ")
# if(name in l):
#     print("your name is in the list")
# else:
#     print("your name is not in the list")


# marks = int(input("Enter Marks: "))

# if(marks <= 100 and marks >= 90):
#     print("Ex")
# elif(marks <90 and marks >=80):
#     print("A")
# elif(marks <80 and marks >= 70):
#     print("B")
# elif(marks < 70 and marks >=60):
#     print("C")
# elif(marks < 60 and marks >=50):
#     print("D")
# elif(marks < 50):
#     print("F")
# else:
#     print("Please enter a valid Number")



# post  = "Rahul is good coder"
# name = input("Enter a name: ")
# if(name in post):
#     print("Rahul in post message")
# else:
#     print("Rahul isn't in post message")




# Chapter 7

# table  = int(input("Enter a Table: "))

# for i in range(1,11):
#     print(f"{table} x {i} = {table*i}")


# l = ["Harry", "Soham", "Sachin", "Rahul"]

# for name in l:
#     if(name.startswith("S")):
#         print(f"Hello {name}")


# i = 1
# table  = int(input("Enter a Table: "))
# while(i<11):
#     print(f"{table} x {i} = {table*i}")
#     i+=1


# number = int(input("Enter a Number: "))

# if number <= 1:
#     print("Not a Prime")
# else:
#     for i in range(2, number):
#         if number % i == 0:
#             print("Not a Prime")
#             break
#     else:
#         print("Number is Prime")



# number = int(input("Enter a Number: "))

# sum = 0
# i = 1
# while(i<=number):
#     sum += i
#     i+= 1

# print(sum)       


# number = int(input("Enter a Number: "))
# fact = 1
# for i in range(1,number+1):
#     fact *= i
# print(f"The factorial of {number} is {fact}")


# n = int(input("Enter a Number: "))

# for i in range(1,n+1):
#     print(" "*(n-i),end="")
#     print("*"*(2*i-1),end="")
#     print("")


# n = int(input("Enter a Number: "))

# for i in range(1,n+1):
#     print("*"*i,end="")
#     print("")
    

# n = int(input("Enter a Number: "))

# for i in range(1,n+1):
#     if(i==1 or i==n):
#         print("*"*n,end="")
#     else:
#         print("*",end="")
#         print(" "*(n-2),end="")
#         print("*",end="")
#     print("")

# n = int(input("Enter a Number: "))
# for i in range(1,11):
#     print(f"{n} x {11-i} = {n*(11-i)}")
    

# Chapter 8

# def greatest(a,b,c):
#     if(a > b and a > c):
#         print(f"{a} is greater than {b} and {c}")
#     elif(b>c and b>a):
#         print(f"{b} is greater than {a} and {c}")
#     else:
#         print(f"{c} is greater than {a} and {b}")

# greatest(54,43,54)
        
    
# def celsiusToFehrenhiet(c):
#     print((c*9/5)+32)
    
# celsiusToFehrenhiet(32)

# n = int(input("Enter a Number: "))
# def factorial(n):
#     if(n<=1):
#         return 1
#     else:
#         return n * factorial(n-1)


# fact = factorial(n)
# print(fact)



# def sum(n):
#     if(n==1):
#         return 1
#     return n + sum(n-1)
# print(sum(4))


# def pattern(n):
#     for i in range(n,0,-1):
#         print("*" * i)
#     print("")    
# pattern(3)



# def pattern(n):
#     if(n==0):
#         return 1
#     print("*" * n)
#     pattern(n-1)

# pattern(4)


# def inch_to_cm(n):
#     print(n * 2.54)

# n = int(input("Enter a value: "))
# inch_to_cm(n)


# def remove(l,word):
#     n = []
#     for i in l:
#         if not(i == word):
#             n.append(i.strip(word))
        
#     return n

# l = ["kiwi","apple","pineapple","orange"]
# print(remove(l,"le"))


# def table(n):
#     for i in range(1,11):
#         print(f"{n} x {i} = {n*i}")

# table(5)


# Chapter 9

# f = open("poems.txt")
# content = f.read()
# word = input("Search for a word: ") 
# if(f"{word}" in content):
#     print(f"{word} is present in content")
# else:
#     print(f"{word} is not present in content")
# f.close()


# import random

# def game():
#     print("You are playing the game..")
#     score = random.randint(1,62)
    
#     with open("hiscore.txt") as f:
#         hiscore = f.read()
#         if(hiscore != ""):
#             hiscore = int(hiscore)
#         else:
#             hiscore = 0 
            
#         print(f"Your score is {score}")
        
#         if(score > hiscore):
#             with open("hiscore.txt","w") as f:
#                 f.write(str(score))
            
#         return score

# game()




# f = open("poems.txt")
# data = f.read()
# print(data)

# word = "sky"

# if word in data:
#     print(data.count(word))

# f.close()

#########################


# with open("file.txt","w") as f:
#     f.write("Donkey is nice Donkey but not a bad Donkey")
#     f.close()
    
# with open("file.txt","r") as f:
#     content = f.read()
    
# print(content)


# word = "Donkey"

# with open("file.txt","r") as f:
#     content = f.read()
# contentNew = content.replace(word,"######")

# with open("file.txt","w") as f:
#     f.write(contentNew)
    
# print(contentNew)


#############

# words = ["Donkey","bad","ganda"]

# with open("file.txt","r") as f:
#     content = f.read()
    
# for word in words:
#     content = content.replace(word, "#" * len(word))
    
# with open("file.txt","w") as f:
#     f.write(content)
    
# print(content)    


############################

# with open("timeless.txt","r") as f:
#     song = f.read()

# word = "shit"
# if(word in song):
#     print(f"{word} present in song")
# else:
#     print(f"{word} is not present in song")

# word = "Shawty"
# with open("timeless.txt") as f:
#     lines = f.readlines()
    
# lineno = 1

# for line in lines:
#     if(word in line):
#         print(f"Yes {word} is present. Line no: {lineno}")
#         break
#     lineno += 1
    
# else:
#     print(f"No {word} is not present")


###################

# with open("timeless.txt","r") as f:
#     content = f.read()

# with open("this.txt","w") as f:
#     f.write(content)
    
####################

# with open("this.txt") as f:
#     content1 = f.read()
    
# with open("timeless.txt") as f:
#     content2 = f.read()
    
# if(content1 == content2):
#     print("Yes these files are identical")
# else:
#     print("No these files are not identical")


################################

# with open("hiscore.txt","w") as f:
#     f.write("")
    
#######################################



##############  Chapter 10  ##############


#1
# class Programmer:
#     company = "Microsoft"
#     def __init__(self,name,salary,pin):
#         self.name = name
#         self.salary = salary
#         self.pin = pin

# p = Programmer("Richie", 700000, 501510)
# print(p.name, p.salary, p.pin, p.company)
        
#2

# class Calculator:
    
#     def __init__(self,n):
#         self.n = n
#     def Square(self):
#         print(f"The Square of {self.n} is {self.n * self.n}")
#     def SquareRoot(self):
#         print(f"The SquareRoot of {self.n} is {self.n**1/2}")
#     def Cube(self):
#         print(f"The Cube of {self.n} is {self.n**3}")
    
# a = Calculator(7)

# a.Square()
# a.Cube()
# a.SquareRoot()


#3 

# class Demo:
#     a = 4
    
# o = Demo()  
# print(o.a)

# o.a = 0
# print(o.a)

# print(Demo.a)

#4

# class Calculator:
    
#     def __init__(self,n):
#         self.n = n
#     def Square(self):
#         print(f"The Square of {self.n} is {self.n * self.n}")
#     def SquareRoot(self):
#         print(f"The SquareRoot of {self.n} is {self.n**1/2}")
#     def Cube(self):
#         print(f"The Cube of {self.n} is {self.n**3}")
    
#     @staticmethod
#     def greet():
#         print("Hello there")
    
    
# a = Calculator(7)
# a.greet()
# a.Square()
# a.Cube()
# a.SquareRoot()


#5

# from random import randint

# class Train:
#     def __init__(self, trainNo):
#         self.trainNo = trainNo
        
#     def book(self, fro, to):
#          print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")
         
#     def getStatus(self):
#         print(f"Train no: {self.trainNo} is running on time")
        
#     def getFare(self, fro, to):
#         print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {randint(222,5555)}")
        
    
# t = Train(12355)
# t.book("Hyderabad","Delhi")
# t.getStatus()
# t.getFare("Hyderabad","Mumbai")   





##########  Chapter 11  ############



# import random

# ''' 
# 1 for snake
# -1 for water
# 0 for gun


# '''


# computer = random.choice([1,-1,0])
# youDic = {"snake" : 1, "water":-1, "gun":0}
# computerDic = {1: "snake", -1:"water", 0: "gun"}
# n = input("Enter your choice: ")
# you = youDic[n]

# if(computer == you):
#     print("it's a draw")
# else:
#     if(computer == 1 and you == -1):
#         print(f"Your Choose {computerDic[-1]}\nComputer Choose {computerDic[1]} Computer Won")
#     elif(computer == 1 and you == 0):
#         print(f"Your Choose {computerDic[0]}\nComputer Choose {computerDic[1]} You Won")
#     elif(computer == -1 and you == 1):
#         print(f"Your Choose {computerDic[1]}\nComputer Choose {computerDic[-1]} You Won")
#     elif(computer == -1 and you == 0):
#         print(f"Your Choose {computerDic[0]}\nComputer Choose {computerDic[-1]} Computer Won")
#     elif(computer == 0 and you == 1):
#         print(f"Your Choose {computerDic[1]}\nComputer Choose {computerDic[0]} Computer Won")
#     elif(computer == 0 and you == -1):
#         print(f"Your Choose {computerDic[0]}\nComputer Choose {computerDic[0]} You Won")
#     else:
#         print("Something went wrong")



import random

'''
1 for snake
-1 for water
0 for gun
'''

computer = random.choice([1, -1, 0])
youDic = {"snake": 1, "water": -1, "gun": 0}
computerDic = {1: "snake", -1: "water", 0: "gun"}
n = input("Enter your choice: ")
you = youDic[n]

if computer == you:
    print("it's a draw")
elif (you - computer) % 3 == 1:
    print(f"Your Choose {computerDic[you]}\nComputer Choose {computerDic[computer]} You Won")
else:
    print(f"Your Choose {computerDic[you]}\nComputer Choose {computerDic[computer]} Computer Won")

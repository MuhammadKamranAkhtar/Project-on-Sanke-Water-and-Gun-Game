import random

computer = random.choice([1, 0, -1])
youstr = input("Enter your choice:")
youDict = {"s" : 1, "w" : -1, "g" : 0}
reverseDict = {1 : "Snake", -1 : "Water", 0 : "Gun"}

you = youDict[youstr]
#  by now we have two numbers (variables) computer and you
print(f"you choose {reverseDict[you]}\nComputer choose {reverseDict[computer]}")

#  its short code below logic is computer - you
if (computer == you):
    print("its draw")
else:
    if((computer - you) == -1 or (computer - you) == 2):
       print("you lose")
    else:
       print("you win")
import random
import os
import re

R = "rock"
P= "paper"
S = "scissors"
choices = ["R","P","S"]
print("""R = rock
P= paper
S = scissors
E = Exit
    """)
while True:
    print ("Rock, Paper, Scissors - Shoot!")

    UC = input("Choose your weapon by [R], [P], [S], [E]: ")
    #It is taking user input
    userChoice = UC.upper()
    if userChoice=="E":
        print("Game over")
        break
    if (not re.match("[SsRrPpEe]", userChoice)) or (len(userChoice) != 1):
        #This line is in case user doesn't type the required single character , hence we ask them again to choose
        print("Please choose a letter:")
        print("[R]ock, [S]cissors, [P]aper or [E]xit")
        continue
    print("You picked ",userChoice)
    #This gives us the player's choice
    computer_Choice = random.choice(choices)
    #This gives us the computer's choice
    print("I chose ",computer_Choice)
    if computer_Choice==userChoice:
         print("Tie")
    if computer_Choice=="R" and userChoice=="S":
        print("I win!")
    if computer_Choice=="R" and userChoice=="P":
        print("Good job, you win!")
    if computer_Choice == "P" and userChoice == "S":
        print("Good job, you win!")
    if computer_Choice == "P" and userChoice == "R":
        print("I win!")
    if computer_Choice == "S" and userChoice == "R":
        print("Good job, you win!")
    if computer_Choice == "S" and userChoice == "P":
        print("I win!")





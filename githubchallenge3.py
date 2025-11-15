# Write a pyon program to play a Stone-Paper-Scissors game against the computer.

import random
us=0
cs=0
while True:
    l=["STONE","PAPER","SCISSORS"]
    computer_guess=random.choice(l)
    print('Choose one:["STONE","PAPER","SCISSORS"]')
    user_guess = input("Enter your guess:").upper()
    print('computer guess is ',computer_guess)
    if user_guess == computer_guess:
        print("Try again")
        print("User:", us)
        print("Computer:", cs)
        x = int(input("1 = play again \n2=exit:::"))

        if x == 2:
            break
    if user_guess == "STONE"and computer_guess == "SCISSORS":
        us=us+1
        print("User:", us)
        print("Computer:", cs)
        x = int(input("1 = play again \n2=exit:::"))

        if x == 2:
            break
    elif user_guess == "SCISSORS" and computer_guess == "PAPER":
        us=us+1
        print("User:", us)
        print("Computer:", cs)
        x = int(input("1 = play again \n2=exit:::"))

        if x == 2:
            break
    elif user_guess == "SCISSORS" and computer_guess == "STONE":
        cs=cs+1
        print("User:", us)
        print("Computer:", cs)
        x = int(input("1 = play again \n2=exit:::"))

        if x == 2:
            break
    elif user_guess == "PAPER" and computer_guess == "SCISSORS":
        cs=cs+1
        print("User:", us)
        print("Computer:", cs)
        x = int(input("1 = play again \n2=exit:::"))

        if x == 2:
            break
    else:
        print("Invalid input")
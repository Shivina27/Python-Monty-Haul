# Author: Shivina
# Date: 13.11.2025
# Discription: A game where you have 3 doors and have to choose one to win a prize

print('Welcome! In this game you will have THREE doors and have to choose ONE. Choose wisely to win a prize 😜')
print('Door 1')
print('Door 2')
print('Door 3')

import random

option = input("Pick one door choose wisely")

doors = ["💵", "👻", "👻"] 


winner = print(random.randrange(1,4)) # picks a random door
if input == winner:
    print('CONGRATS! You found the money YOURE RICH 🥳') # sees if you won or not
else: print('This door just opened ')
  

awnser = input("Do you want to change your door? (yes/no): ")
if awnser.lower () == "yes":
    doors = [":💵:", ":👻:", ":👻:"]
    random.shuffle(doors)
    choice = input("Choose the door that opened to change it: ") # Ask the player to choose which door they want to change to
    
    if doors[int(choice) - 1] == ":💵:": # Check if the chosen door has the MONEY
    
        print("CONGRATS!  You found the money! YOURE RICH 🥳")
    else:
        print("LOSER YOU LOST BOOOO.😔")
    awnser = print("You DONT have any chances left: ")
else:
    print("Game ended 🤩.")

# this automates the game so that the user doesnt have physicly enter the code every time


 

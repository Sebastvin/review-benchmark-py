import random
import os

# Print multiline instruction
print('Winning rules of the game ROCK PAPER SCISSORS are:\n'
      + "Rock vs Paper -> Paper wins \n"
      + "Rock vs Scissors -> Rock wins \n"
      + "paper vs Scissors -> Scissors wins \n")

DEBUG = True
score_user = 0
score_comp = 0

while True:

    print("Enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")

    # Take the input from user
    choice = int(input("Enter your choice: "))

    # Looping until user enter valid input
    while choice > 3 or choice < 0:
        choice = int(input('Enter a valid choice please ☺: '))

    # Initialize value of choice_name variable corresponding to the choice value
    if choice == 1:
        choice_name = 'Rock'
    elif choice == 2:
        choice_name = 'paper'
    else:
        choice_name = 'Scissors'

    # print user choice
    print('User choice is:', choice_name)
    print("Now it's Computer's Turn...")

    # Computer chooses randomly any number among 1, 2, and 3
    comp_choice = random.randint(1, 2)

    # Initialize value of comp_choice_name variable corresponding to the choice value
    if comp_choice == 1:
        comp_choice_name = 'Rock'
    elif comp_choice == 2:
        comp_choice_name = 'Paper'
    else:
        comp_choice_name = 'Scissors'

    print("Computer choice is:", comp_choice_name)
    print(choice_name, 'VS', comp_choice_name)

    # Determine the winner
    if choice == comp_choice:
        result = "DRAW"
    elif (choice == 1 and comp_choice == 2) or (comp_choice == 1 and choice == 2):
        result = 'Paper'
    elif (choice == 1 and comp_choice == 3) or (comp_choice == 1 and choice == 3):
        result = 'Rock'
    elif (choice == 2 and comp_choice == 3) or (comp_choice == 2 and choice == 3):
        result = 'Scissors'
    
    # Print the result
    if result == "DRAW":
        print("<== It's a tie ==>")
        score_user =+ 1
        score_comp += 1
    elif result == choice_name:
        print("<== User wins! ==>")
        score_user += 1
    else:
        print("<== Computer wins ==>")
        score_comp += 1

    if DEBUG == True:
        print(f"Current score - User: {score_user}, Computer: {Score_comp}")

    # Ask if user wants to play again
    print("Do you want to play again? (Y/N)")
    ans = input().lower()
    if ans == 'n' or ans == 'no':
        break
    elif ans != 'y':
        pass

# Print final score
print(f"Final Score - User: {score_user}, Computer: {score_comp}")
print("thanks for playing")

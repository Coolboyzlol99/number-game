#Starting print
print("In this game I have made a number game.")

#Game
import random
playing = True
number = str(random.randint(0, 9))
print("I have selected a number from 0 to 9, you have to guees it. Only 1 guess at a time. \n")

while playing:
    guess = input("Enter your guess: ")
    if number == guess:
        print("You won the game! ")
        print("The number was", number)
        break

    else:
        print("WRONG, try again.")
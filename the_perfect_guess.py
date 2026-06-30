'''
We are going to write a program that generates a random number and asks the user to
guess it.
If the player's guess is higher than the actual number, the program displays “Lower
number please” .
Similarly, if the user's guess is too low, the program prints “Higher number please” .
When the user guesses the correct number, the program displays the number of
guesses the player used to arrive at the number.
'''
import random


run = True
while run:
    number = random.randint(1,10)
    guesses = 1

    while True:
        guess = int(input("Enter your guess:  "))
        if guess == number:
            print("You guessed Right")
            break
        elif guess>number:
            print("Lower Number please")
        elif guess<number:
            print("Higher Number please")
        guesses+=1
    print(f"You took {guesses} guesses to guess the correct number")
    choice = input("Play again? (Y/N): ").lower()

    if choice == "n":
        run = False
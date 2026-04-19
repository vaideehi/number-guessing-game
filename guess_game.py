# Number Guessing Game
#This program generates a random number between 1 and 100
#The user tries to guess the number 

import random

#Generate random number 
number = random.randint(1,100)

guess = None
attempts = 0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")

#Loop until the correct number is guessed
while guess != number:
    guess = int(input("Enter your guess: "))
    attempts += 1
    
    if guess < number:
        print(" Too low! Try again.")
    elif guess > number:
        print (" Too high! Try again")
    else: 
        print ("Congratulations! You guessed the number.")
        print ("Total attempts:", attempts)        
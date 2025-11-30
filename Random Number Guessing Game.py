## Importing random function
import random

## Defining the game function
def game():
    random.seed()
    number = random.randint(1,50)
    attempt_count = 0

    while True:
        guess = int (input ('Enter a number 1-50: '))
        attempt_count = attempt_count + 1

        if guess == number:
            print (f'YOUR GUESS IS CORRECT! YOU GOT IT IN {attempt_count} TRIES!')
            break
        elif guess > number:
            print ('You guessed wrong. Your guess is to high')
        elif guess < number:
            print ('You guessed wrong. Your guess is too low.')
## Function Ends

## Loop to allow the player to play multiple rounds of the game
while True:
    game()

    while True:
     replay = int (input ('Do you want to play another round? (1 - Yes, 0 - No): '))
    
     if replay == 1:
        break
     elif replay == 0:
        print ('Bye!')
        exit()
     else:
        print ('Not a valid input')



            

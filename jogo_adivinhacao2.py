import random

number=random.randint(1,5)

tries=5

while tries<5:
    guesses=int(input('Type your guess from 1 to 5: '))
    tries+=1
    if guesses==number:
        print('You guessed the correct number!')
    elif guesses<number:
        print('The number is larger...')
    else:
        print('The number is smaller...')
if guesses!=number:
    print(f'Congratulations! You guessed the right number.')

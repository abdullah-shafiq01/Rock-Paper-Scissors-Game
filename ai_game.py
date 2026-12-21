import random

choices = ['rock', 'paper', 'scissors']
user = input('Enter rock, paper or scissors: ').strip().lower()
computer = random.choice(choices)
print('Computer chose:', computer)

if user not in choices:
    print('Invalid choice!')
elif user == computer:
    print("It's a tie!")
elif (user, computer) in [('rock', 'scissors'), ('paper', 'rock'), ('scissors', 'paper')]:
    print('You win!')
else:
    print('Computer wins!')

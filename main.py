import random
from art import logo

print('Welcome to the number guessing game!')
print(logo)

computer_choice = random.randint(1,101)
# print(computer_choice)

difficulty = input('easy or hard: ')
if difficulty == "easy":
    attempt = 10
    print(f'you have total {attempt} attempts.')
elif difficulty == "hard":
    attempt = 5
    print(f'you have total {attempt} attempts.')
else:
    print('Error from your side')

def compare_numbers(user, computer, attempt):
    if user < computer:
        print('too low')
        attempt -= 1
    elif user > computer:
        print('too high')
        attempt -= 1
    else:
        print('you got the correct guess')
    return attempt

game_over = False
while attempt > 0 or not game_over:
    user_choice = int(input('your guess: '))
    attempt = compare_numbers(user_choice, computer_choice, attempt)
    if user_choice == computer_choice:
        break
    print(f'you have {attempt} attempts left.')
    if attempt == 0:
        game_over = True

import json
from habit_functions import add, delete, check_streak, add_to_streak, habits_complete_today
filename = 'username1.json'
habit_file = 'habits.json'
money_saved = 'money_saved.json'
flag = True
try:
    with open(habit_file) as h:
        habits = json.load(h)
except FileNotFoundError:
    habits = []
    with open(habit_file, 'w') as h:
        json.dump(habits, h)

#Opens habit list and initializes code

try:
    print(f"\nHello! This is Evan's Habit Tracker App. Thank you for being here today!")
    with open(filename) as f:
        username1 = json.load(f)
except FileNotFoundError:
    username1 = input('What can I call you?   ')
    with open(filename, 'w') as f:
        json.dump(username1, f)
        print(f'Nice to meet you, {username1}! Lets start making some habits.')
else:
    print(f"Welcome back, {username1}! Lets start making some habits.")
#Introduction code.

while flag == True:
    prompt = 'What would you like to do?'
    prompt += '\n\t ----------------------'
    prompt += "\n\t (1) Check a habit's streak"
    prompt += '\n\t (2) Mark a habit as complete'
    prompt += '\n\t (3) Add a habit'
    prompt += '\n\t (4) Delete a habit'
    prompt += '\n\t (5) Quit the Program'
    prompt += '\n\t ----------------------'
    prompt += '\n:'
    action = input(prompt).lower().strip()
    if action in ['check', '1', 'one']:
        check_streak()
    elif action in ['mark', '2', 'two']:
        add_to_streak()
    elif action in ['add', '3', 'three']:
        add()
    elif action in ['delete', '4', 'four']:
        delete()
    elif action in ['quit', '5', 'q', 'five']:
        print('Thank you for signing on today!')
        break
    else:
        print("I'm sorry, I didn't understand.")
        print("Please enter the number of the action you would like to take.")


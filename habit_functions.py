import json, datetime

def display():
    habit_file = 'habits.json'
    try:
        with open(habit_file) as h:
            habits = json.load(h)
    except FileNotFoundError:
        habits = []
        with open(habit_file, 'w') as h:
            json.dump(habits, h)
    print('These are the habits you currently have:')
    print('\t ----------------------')
    for habit in habits:
        print(f'\t({habits.index(habit) + 1}) {habit['habit']}')
    print('\t ----------------------')

def add():
    display()
    habit_file = 'habits.json'
    with open(habit_file) as h:
        habits = json.load(h)
    new_habit = {}
    new_habit['habit'] = input('Please enter the habit you would like to keep track of: ')
    new_habit['streak'] = -1
    new_habit['last_streaked_date'] = datetime.date.today().isoformat()
    new_habit['completion_check'] = False
    habits.append(new_habit)
    with open(habit_file, 'w') as h:
        json.dump(habits, h)
        
def delete():
    display()
    habit_file = 'habits.json'
    with open(habit_file) as h:
        habits = json.load(h)
    if habits:
        while True:
            try:
                deleted_habit = int(input('Please enter the number of the habit you would like to delete: '))
                habit_to_delete = habits[deleted_habit - 1]
            except ValueError:
                print('Enter the number like you would in a math problem.')
            except IndexError:
                print('Enter a number that is listed.')
            else:
                break
        print(f'The habit "{habits[deleted_habit - 1]['habit']}" has been deleted.')
        del habits[deleted_habit - 1]
        with open(habit_file, 'w') as h:
            json.dump(habits, h)
    else:
        print('Please select "(1) Add a habit" to start your journey.')
            


def add_to_streak():
    display()
    habit_file = 'habits.json'
    today = datetime.date.today()

    with open(habit_file) as h:
        habits = json.load(h)
    if habits:
        while True:
            try:
                marked_habit = int(input('Please enter the number of the habit you would like to mark complete for today: '))
                habit_to_mark = habits[marked_habit - 1]
                habit_to_mark['completion_check'] = True
                last_date = datetime.datetime.strptime(habit_to_mark['last_streaked_date'], "%Y-%m-%d").date()
            except ValueError:
                print('Enter the number like you would in a math problem.')
            except IndexError:
                print('Enter a number that is listed.')
            else:
                break
        if habit_to_mark['streak'] == -1:
            habit_to_mark['streak'] = 1
            print(f'Congratualations! You just started a new habit. Your "{habit_to_mark['habit']}" streak is now {habit_to_mark['streak']}!')
            last_date = today
            habit_to_mark['last_streaked_date'] = today.isoformat()
            with open(habit_file, 'w') as r:
                json.dump(habits, r)
        else:
            if last_date == today:
                print(f'You have already marked "{habit_to_mark['habit']}" complete today. Come back tomorrow to add to it!')
            elif last_date == today - datetime.timedelta(days = 1):
                habit_to_mark['streak'] += 1
                last_date = today
                habit_to_mark['last_streaked_date'] = today.isoformat()
                print(f'Thanks for coming in today! Your streak is now {habit_to_mark['streak']}.')
            else:
                last_date = today
                habit_to_mark['last_streaked_date'] = today.isoformat()
                habit_to_mark['streak'] = 1
                fail_message = "It looks like you missed a day... but that's okay! You're here now, and that shows you still care!"
                fail_message += f"\nYour streak has been reset to {habit_to_mark['streak']}" 
                print(fail_message)

            with open(habit_file, 'w') as r:
                json.dump(habits, r)
    else:
        print('Please select "(1) Add a habit" to start your journey.')

def check_streak():

    display()
    today = datetime.date.today()
    habit_file = 'habits.json'
    with open(habit_file) as h:
        habits = json.load(h)
    if habits:
        while True:
            try:
                checked_habit = int(input('Please enter the number of the habit you would like to check: '))
                habit_to_check = habits[checked_habit - 1]
                last_date = datetime.datetime.strptime(habit_to_check['last_streaked_date'], "%Y-%m-%d").date()
            except ValueError:
                print('Enter the number like you would in a math problem.')
            except IndexError:
                print('Enter a number that is listed.')
            else:
                break
        if habit_to_check['streak'] == -1:
            print(f'Your "{habit_to_check['habit']}" habit currently has a streak of 0. You should start your habit today!')
        else:
            if last_date not in [today, (today - datetime.timedelta(days = 1))]:
                habit_to_check['streak'] = 0
                with open(habit_file, 'w') as r:
                    json.dump(habits, r)
            with open(habit_file) as h:
                habits = json.load(h)
            print(f'Your "{habits[checked_habit - 1]['habit']}" habit currently has a streak of {habits[checked_habit - 1]['streak']}. Keep up the good work!')
    else:
        print('Please select "(3) Add a habit" to start your journey.')

def habits_complete_today():
    habit_file = 'habits.json'

    money_saved = 'money_saved.json'


    today = datetime.date.today().isoformat()
    yesterday = (datetime.date.today() - datetime.timedelta(days = 1)).isoformat()
    with open(habit_file) as h:
        habits = json.load(h)
        habits_complete_today = 0
        for habit in habits:
            if habit['completion_check'] == True:
                if habit['last_streaked_date'] == today:
                    habits_complete_today +=1
                else:
                    habit['completion_check'] = False
        if len(habits) == habits_complete_today and len(habits) != 0:
            while True:
                try:
                    with open(money_saved) as m:
                        money = json.load(m)
                        if money['last_streaked_date'] == yesterday:
                            money['amount'] += 5
                            money['last_streaked_date'] = today
                            print(f'Congratualations!! You completed all of your habits today. You now have {money['amount']} dollars saved for charity. Thank you!!')

                except FileNotFoundError:
                    money = {}
                    money['amount'] = 0
                    money['last_streaked_date'] = yesterday
                    with open(money_saved, 'w') as m:
                        json.dump(money, m)
                else: 
                    break
            with open(money_saved, 'w') as m:
                json.dump(money, m)


        print(f'You have completed {habits_complete_today} habits today.')



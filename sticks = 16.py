import random
def monty_hall(simulations=1000):
    win_switch = win_stay = 0
    for _ in range(simulations):
        prize = random.randint(0, 2)
        choice = random.randint(0, 2)
        doors = [0, 1, 2]
        doors.remove(choice)
        if prize in doors:
            doors.remove(prize)
        open_door = random.choice(doors)
        switch_choice = 3 - choice - open_door
        if switch_choice == prize:
            win_switch += 1
        if choice == prize:
            win_stay += 1
    print("Switch wins:", win_switch)
    print("Stay wins:", win_stay)

monty_hall()

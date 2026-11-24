import random


def count_six():
    # rolls the dice
    dice_roll = [random.randint(1, 7) for _ in range(100)]
    six_times = 0

    for roll_number in range(100):
        if dice_roll[roll_number] == 6:
            six_times += 1
    print(six_times)
import os


def clear_screen():
    os.system("cls")

def gotoxy(x, y):
    print(f"\033[{y};{x}H", end="")

def pause():

    input("\nPress enter...")
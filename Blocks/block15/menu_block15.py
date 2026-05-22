from core.menu import Menu

from Blocks.block15.block_15_exercises import Block15Exercises


def block_15_menu():

    exercises = Block15Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 15",
        options,
        30,
        5
    )

    menu.show()
from core.menu import Menu

from Blocks.block10.block_10_exercises import Block10Exercises


def block_10_menu():

    exercises = Block10Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 10",
        options,
        30,
        5
    )

    menu.show()
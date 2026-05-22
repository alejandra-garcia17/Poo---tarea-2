from core.menu import Menu

from Blocks.block9.block_9_exercises import Block9Exercises


def block_9_menu():

    exercises = Block9Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 9",
        options,
        30,
        5
    )

    menu.show()
from core.menu import Menu

from Blocks.block14.block_14_exercises import Block14Exercises


def block_14_menu():

    exercises = Block14Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 14",
        options,
        30,
        5
    )

    menu.show()
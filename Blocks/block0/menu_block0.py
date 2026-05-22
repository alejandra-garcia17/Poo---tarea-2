from core.menu import Menu

from Blocks.block0.block_0_exercises import Block0Exercises


def block_0_menu():

    exercises = Block0Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 0",
        options,
        30,
        5
    )

    menu.show()
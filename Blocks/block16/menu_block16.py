from core.menu import Menu

from Blocks.block16.block_16_exercises import Block16Exercises


def block_16_menu():

    exercises = Block16Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 16",
        options,
        30,
        5
    )

    menu.show()
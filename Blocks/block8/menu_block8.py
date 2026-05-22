from core.menu import Menu

from Blocks.block8.block_8_exercises import Block8Exercises


def block_8_menu():

    exercises = Block8Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 8",
        options,
        30,
        5
    )

    menu.show()
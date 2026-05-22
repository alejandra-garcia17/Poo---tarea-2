from core.menu import Menu

from Blocks.block17.block_17_exercises import Block17Exercises


def block_17_menu():

    exercises = Block17Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 17",
        options,
        30,
        5
    )

    menu.show()
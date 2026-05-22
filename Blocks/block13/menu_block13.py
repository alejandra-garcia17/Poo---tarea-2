from core.menu import Menu

from Blocks.block13.block_13_exercises import Block13Exercises


def block_13_menu():

    exercises = Block13Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 13",
        options,
        30,
        5
    )

    menu.show()
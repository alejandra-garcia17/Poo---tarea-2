from core.menu import Menu

from Blocks.block1.block_1_exercises import Block1Exercises


def block_1_menu():

    exercises = Block1Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 1",
        options,
        30,
        5
    )

    menu.show()
from core.menu import Menu

from Blocks.block4.block_4_exercises import Block4Exercises


def block_4_menu():

    exercises = Block4Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 4",
        options,
        30,
        5
    )

    menu.show()
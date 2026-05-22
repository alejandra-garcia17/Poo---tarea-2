from core.menu import Menu

from Blocks.block11.block_11_exercises import Block11Exercises


def block_11_menu():

    exercises = Block11Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 11",
        options,
        30,
        5
    )

    menu.show()
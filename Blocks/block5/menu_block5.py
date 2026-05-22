from core.menu import Menu

from Blocks.block5.block_5_exercises import Block5Exercises


def block_5_menu():

    exercises = Block5Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 5",
        options,
        30,
        5
    )

    menu.show()
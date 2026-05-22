from core.menu import Menu

from Blocks.block12.block_12_exercises import Block12Exercises


def block_12_menu():

    exercises = Block12Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 12",
        options,
        30,
        5
    )

    menu.show()
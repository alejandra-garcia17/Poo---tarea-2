from core.menu import Menu

from Blocks.block6.block_6_exercises import Block6Exercises


def block_6_menu():

    exercises = Block6Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 6",
        options,
        30,
        5
    )

    menu.show()
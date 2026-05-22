from core.menu import Menu

from Blocks.block7.block_7_exercises import Block7Exercises


def block_7_menu():

    exercises = Block7Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 7",
        options,
        30,
        5
    )

    menu.show()
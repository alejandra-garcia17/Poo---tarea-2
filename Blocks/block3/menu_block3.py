from core.menu import Menu

from Blocks.block3.block_3_exercises import Block3Exercises


def block_3_menu():

    exercises = Block3Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 3",
        options,
        30,
        5
    )

    menu.show()
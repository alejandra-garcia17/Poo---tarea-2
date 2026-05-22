from core.menu import Menu

from Blocks.block2.block_2_exercises import Block2Exercises


def block_2_menu():

    exercises = Block2Exercises()

    options = [

        ("Exercise 1", exercises.exercise_1),
        ("Exercise 2", exercises.exercise_2),
        ("Exercise 3", exercises.exercise_3),
        ("Exercise 4", exercises.exercise_4),

        ("Return", None)
    ]

    menu = Menu(
        "BLOCK 2",
        options,
        30,
        5
    )

    menu.show()
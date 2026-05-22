from core.ui_helper import run_ui_exercise
from core.screen import gotoxy
from functools import reduce

class Block15Exercises:

    def exercise_1(self):
        original = [2, 4, 6]
        result = list(map(lambda x: x + 1, original))

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- map(lambda x: x+1, list) ---")
            gotoxy(x + 3, y + 5)
            print(f"Original : {original}")
            gotoxy(x + 3, y + 7)
            print(f"After map: {result}")
            gotoxy(x + 3, y + 9)
            print("map() applies the lambda to EACH element.")

        run_ui_exercise("EXERCISE 1 - map()", 55, 14, content)

    def exercise_2(self):
        original = [1, 2, 3, 4, 5]
        result = list(filter(lambda x: x > 3, original))

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- filter(lambda x: x > 3, list) ---")
            gotoxy(x + 3, y + 5)
            print(f"Original   : {original}")
            gotoxy(x + 3, y + 7)
            print(f"After filter (x > 3): {result}")
            gotoxy(x + 3, y + 9)
            print("filter() keeps only elements where lambda returns True.")

        run_ui_exercise("EXERCISE 2 - filter()", 60, 14, content)

    def exercise_3(self):
        original = [1, 2, 3, 4]
        result = reduce(lambda x, y: x * y, original)

        steps = []
        acc = original[0]
        for val in original[1:]:
            steps.append(f"{acc} * {val} = {acc * val}")
            acc *= val

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- reduce(lambda x,y: x*y, list) ---")
            gotoxy(x + 3, y + 5)
            print(f"List: {original}")
            gotoxy(x + 3, y + 7)
            print("Step by step:")
            for i, step in enumerate(steps):
                gotoxy(x + 5, y + 8 + i)
                print(step)
            gotoxy(x + 3, y + 8 + len(steps) + 1)
            print(f"Final result: {result}")

        run_ui_exercise("EXERCISE 3 - reduce()", 60, 16, content)

    def exercise_4(self):
        words = ["sun", "star", "moon", "sea"]
        ordered = sorted(words, key=lambda p: len(p))

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Higher-order function: sorted + key ---")
            gotoxy(x + 3, y + 5)
            print(f"Original list: {words}")
            gotoxy(x + 3, y + 7)
            print("Call: sorted(words, key=lambda p: len(p))")
            gotoxy(x + 3, y + 9)
            print(f"Result (by length): {ordered}")

        run_ui_exercise("EXERCISE 4 - sorted with key", 65, 14, content)
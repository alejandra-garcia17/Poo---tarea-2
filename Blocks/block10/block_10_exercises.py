from core.ui_helper import run_ui_exercise
from core.screen import gotoxy


class Block10Exercises:

    def exercise_1(self):
        person = {"name": "Pedro", "age": 20, "city": "Babahoyo"}

        val_bracket = person["name"]
        val_get = person.get("city", "Unknown")
        val_missing = person.get("phone", "Not found")

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Dict: {person}")
            gotoxy(x + 3, y + 5)
            print(f"person['name']               = '{val_bracket}'")
            gotoxy(x + 3, y + 6)
            print(f"person.get('city')           = '{val_get}'")
            gotoxy(x + 3, y + 7)
            print(f"person.get('phone','Not found') = '{val_missing}'")

        run_ui_exercise("EXERCISE 1 - Dict Access", 65, 14, content)

    def exercise_2(self):
        person = {"name": "Melanie", "age": 21, "city": "Babahoyo"}

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Iterating with .items() ---")
            for i, (key, value) in enumerate(person.items()):
                gotoxy(x + 5, y + 5 + i)
                print(f"{key}: {value}")

        run_ui_exercise("EXERCISE 2 - Dict Iteration", 55, 12, content)

    def exercise_3(self):
        original = {"a": 1}
        ref_copy = original         
        real_copy = original.copy() 

        ref_copy["b"] = 2           

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Dict Reference vs Copy ---")
            gotoxy(x + 3, y + 5)
            print(f"original  = {original}  <- also changed!")
            gotoxy(x + 3, y + 6)
            print(f"ref_copy  = {ref_copy}  <- same object")
            gotoxy(x + 3, y + 7)
            print(f"real_copy = {real_copy}  <- independent, unchanged")
            gotoxy(x + 3, y + 9)
            print("Use dict.copy() to avoid shared mutations.")

        run_ui_exercise("EXERCISE 3 - Dict Reference", 65, 14, content)

    def exercise_4(self):
        words = ["sun", "moon", "sun", "star", "moon", "sun"]
        
        frequencies = {}
        for word in words:
            if word in frequencies:
                frequencies[word] += 1
            else:
                frequencies[word] = 1

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Word Frequency Counter ---")
            
            gotoxy(x + 3, y + 5)
            print(f"Original list: {words}")
            
            gotoxy(x + 3, y + 7)
            print("Calculated Frequencies:")
            
            i = 0
            for word, count in frequencies.items():
                gotoxy(x + 5, y + 9 + i)
                print(f"• '{word}': appears {count} time(s)")
                i += 1

        run_ui_exercise("EXERCISE - Word Frequency", 65, 15, content)

import os
from core.ui_helper import run_ui_exercise
from core.screen import gotoxy
from core.file_utils import get_path, save_json, load_json

class Block16Exercises:

    def exercise_1(self):
        filepath = get_path("exercise1.txt")

        with open(filepath, "w") as f:
            f.write("Python\n")
            f.write("Is awesome!\n")

        with open(filepath, "r") as f:
            content_read = f.read()

        lines = content_read.strip().splitlines()

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Written to: {os.path.basename(filepath)}")
            gotoxy(x + 3, y + 5)
            print("Content read back:")
            for i, line in enumerate(lines):
                gotoxy(x + 5, y + 6 + i)
                print(line)

        run_ui_exercise("EXERCISE 1 - File Read/Write", 60, 12, content)

    def exercise_2(self):
        """Guarda un dict en JSON y lo vuelve a cargar."""
        data = {"x": 10, "y": 20}
        filepath = save_json(data, "exercise2.json")
        loaded = load_json("exercise2.json")

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Saved: {data}  ->  {os.path.basename(filepath)}")
            gotoxy(x + 3, y + 5)
            print(f"Loaded back: {loaded}")
            gotoxy(x + 3, y + 7)
            print(f"x = {loaded['x']}  |  y = {loaded['y']}")

        run_ui_exercise("EXERCISE 2 - JSON Save & Load", 60, 12, content)

    def exercise_3(self):
        """Guarda lista de 2 usuarios en JSON, carga y recorre con for."""
        users = [
            {"name": "Ana", "age": 20},
            {"name": "Luis", "age": 30}
        ]

        filepath = save_json(users, "exercise3.json")
        loaded_users = load_json("exercise3.json")

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Saved {len(loaded_users)} users to {os.path.basename(filepath)}")
            gotoxy(x + 3, y + 5)
            print("Users loaded:")
            for i, user in enumerate(loaded_users):
                gotoxy(x + 5, y + 6 + i)
                print(f"[{i}] Name: {user['name']} | Age: {user['age']}")

        run_ui_exercise("EXERCISE 3 - JSON User List", 60, 12, content)
    
    def exercise_4(self):
        data = {
            "curso": "Python Básico",
            "estudiantes": [
                {"nombre": "Ana", "edad": 20},
                {"nombre": "Luis", "edad": 30},
                {"nombre": "María", "edad": 25}
            ]
        }

        filepath = save_json(data, "exercise4.json")
        loaded_data = load_json("exercise4.json")

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print(f"Saved course data to {os.path.basename(filepath)}")
            gotoxy(x + 3, y + 5)
            print(f"Curso: {loaded_data['curso']}")
            gotoxy(x + 3, y + 7)
            print("Estudiantes:")
            for i, est in enumerate(loaded_data["estudiantes"]):
                gotoxy(x + 5, y + 8 + i)
                print(f"[{i}] Nombre: {est['nombre']} | Edad: {est['edad']}")

        run_ui_exercise("EXERCISE 4 - JSON Nested Dict", 65, 14, content)
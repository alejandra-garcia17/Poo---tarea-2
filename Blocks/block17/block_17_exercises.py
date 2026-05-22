import json
from core.ui_helper import run_ui_exercise
from core.screen import gotoxy

# ── EXERCISE 1: PromedioMixin ─────────────────────────────────
class PromedioMixin:

    def calcular_promedio(self, notas: list) -> float:
        if not notas:
            raise ValueError("The grades list cannot be empty.")
        if not all(isinstance(n, (int, float)) for n in notas):
            raise TypeError("All grades must be numbers.")
        return sum(notas) / len(notas)

class Estudiante(PromedioMixin):
    def __init__(self, name: str, notas: list):
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty.")
        self.name = name
        self.notas = notas

    def mostrar_promedio(self):
        avg = self.calcular_promedio(self.notas)
        return f"{self.name}: notes={self.notas}  average={avg:.1f}"

# ── EXERCISE 2: ValidacionMixin ──────────────────────────────
class ValidacionMixin:

    def validar_email(self, email: str) -> bool:
        if not isinstance(email, str):
            raise TypeError("Email must be a string.")
        return "@" in email and ".com" in email

    def validar_edad(self, edad: int) -> bool:
        if not isinstance(edad, int):
            raise TypeError("Age must be an integer.")
        return edad >= 18

class Usuario(ValidacionMixin):
    def __init__(self, name: str, email: str, edad: int):
        if not name or not name.strip():
            raise ValueError("Username cannot be empty.")
        self.name = name
        self.email = email
        self.edad = edad

    def registrar(self):
        email_ok = self.validar_email(self.email)
        edad_ok = self.validar_edad(self.edad)
        return email_ok, edad_ok

# ── EXERCISE 3: ExportarMixin ──────────────────────────
class ExportarMixin:

    def exportar_json(self, datos: list) -> str:
        if not isinstance(datos, list):
            raise TypeError("Data must be a list.")
        return json.dumps(datos, indent=2)

    def exportar_csv(self, datos: list) -> str:
        if not isinstance(datos, list) or not datos:
            raise ValueError("Data must be a non-empty list of dicts.")
        headers = list(datos[0].keys())
        rows = [",".join(headers)]
        for row in datos:
            rows.append(",".join(str(row.get(h, "")) for h in headers))
        return "\n".join(rows)

class Reporte(ExportarMixin):
    def __init__(self, title: str, datos: list):
        if not title or not title.strip():
            raise ValueError("Report title cannot be empty.")
        if not datos:
            raise ValueError("Report data cannot be empty.")
        self.title = title
        self.datos = datos

# ── EXERCISE 4 ──────────────────────────
class LoggerMixin:
    def log_to_json(self, data, filename="exercise4_log.json"):
        """Guarda datos en un archivo JSON como log."""
        with open(filename, "w") as f:
            json.dump(data, f, indent=2)
        return filename

class Operacion(LoggerMixin):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def sumar(self):
        return self.a + self.b

class Block17Exercises:

    def exercise_1(self):
        students = [
            Estudiante("Ana", [8, 9, 10]),
            Estudiante("Luis", [6, 7, 5]),
            Estudiante("Sofia", [10, 10, 9]),
        ]

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- PromedioMixin ---")
            gotoxy(x + 3, y + 5)
            print("class PromedioMixin:")
            gotoxy(x + 5, y + 6)
            print("def calcular_promedio(self, notas): ...")
            gotoxy(x + 3, y + 8)
            print("class Estudiante(PromedioMixin): ...")
            gotoxy(x + 3, y + 10)
            print("Results:")
            for i, s in enumerate(students):
                gotoxy(x + 5, y + 11 + i)
                print(s.mostrar_promedio())

        run_ui_exercise("EXERCISE 1 - PromedioMixin", 65, 18, content)

    def exercise_2(self):
        test_users = [
            ("Ana",  "ana@gmail.com", 25),
            ("Luis", "luisgmail",     17),
            ("Sol",  "sol@hotmail.com", 16),
        ]

        results = []
        for name, email, edad in test_users:
            u = Usuario(name, email, edad)
            email_ok, edad_ok = u.registrar()
            results.append((name, email, edad, email_ok, edad_ok))

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- ValidacionMixin: email + edad ---")
            gotoxy(x + 3, y + 5)
            print(f"{'Name':<8} {'Email':<20} {'Age':<5} {'Email OK':<10} {'Age OK'}")
            gotoxy(x + 3, y + 6)
            print("─" * 55)
            for i, (name, email, edad, eo, ao) in enumerate(results):
                gotoxy(x + 3, y + 7 + i)
                print(f"{name:<8} {email:<20} {edad:<5} {str(eo):<10} {ao}")

        run_ui_exercise("EXERCISE 2 - ValidacionMixin", 70, 14, content)

    def exercise_3(self):
        ventas = [
            {"product": "Laptop", "qty": 2, "price": 900},
            {"product": "Mouse",  "qty": 5, "price": 25},
        ]

        report = Reporte("Sales Report", ventas)
        json_output = report.exportar_json(ventas)
        csv_output = report.exportar_csv(ventas)
        csv_lines = csv_output.splitlines()

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- ExportarMixin: JSON & CSV ---")
            gotoxy(x + 3, y + 5)
            print("JSON output (first 3 lines):")
            for i, line in enumerate(json_output.splitlines()[:4]):
                gotoxy(x + 5, y + 6 + i)
                print(line)
            gotoxy(x + 3, y + 11)
            print("CSV output:")
            for i, line in enumerate(csv_lines):
                gotoxy(x + 5, y + 12 + i)
                print(line)

        run_ui_exercise("EXERCISE 3 - ExportarMixin", 70, 18, content)
    
    def exercise_4(self):
        """Usa LoggerMixin para exportar resultado de una operación."""
        op = Operacion(7, 5)
        resultado = op.sumar()
        filepath = op.log_to_json({"a": op.a, "b": op.b, "resultado": resultado})

        def content(x, y):
            gotoxy(x + 3, y + 3)
            print("--- Mixin aplicado: LoggerMixin ---")
            gotoxy(x + 3, y + 5)
            print(f"Operación: {op.a} + {op.b} = {resultado}")
            gotoxy(x + 3, y + 7)
            print(f"Resultado exportado a: {filepath}")

        run_ui_exercise("EXERCISE 4 - LoggerMixin", 65, 14, content)
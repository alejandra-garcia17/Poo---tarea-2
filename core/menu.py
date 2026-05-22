from core.frame import Frame
from core.screen import clear_screen, gotoxy

class Menu:

    def __init__(self, title, options, x, y):
        self.title = title
        self.options = options
        self.x = x
        self.y = y
        self.frame = Frame()

    def draw(self):
        clear_screen()

        # Altura dinámica: título + opciones + línea de entrada + márgenes
        height = len(self.options) + 7  
        self.frame.draw(self.x, self.y, 40, height)

        # Centrar el título automáticamente
        title_x = self.x + (40 - len(self.title)) // 2
        gotoxy(title_x, self.y + 1)
        print(self.title)

        # Dibujar opciones
        for index, (text, action) in enumerate(self.options):
            gotoxy(self.x + 3, self.y + 3 + index)
            print(f"{index + 1}) {text}")

    def show(self):
        while True:
            self.draw()
            # Línea de entrada justo debajo de la última opción
            gotoxy(self.x + 3, self.y + len(self.options) + 4)
            option = input("Select option: ")

            selected_index = int(option) - 1
            text, action = self.options[selected_index]

            if action:
                action()
            else:
                break

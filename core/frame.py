from core.screen import gotoxy


class Frame:

    def draw(self, x, y, width, height):

        # línea superior
        gotoxy(x, y)
        print("╔" + "═" * width + "╗")

        # lados
        for i in range(1, height + 1):

            gotoxy(x, y + i)
            print("║" + " " * width + "║")

        # línea inferior
        gotoxy(x, y + height + 1)
        print("╚" + "═" * width + "╝")
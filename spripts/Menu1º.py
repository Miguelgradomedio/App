import curses
import subprocess
from locale import strcoll
from pathlib import Path

def opcion1(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "Has elegido la opcion 1")
    stdscr.addstr(1, 0, "Pulsa una tecla para volver al menu")
    stdscr.getch()

def opcion2(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "Has elegido la opcion 2")
    stdscr.addstr(1, 0, "Pulsa una tecla para volver al menu")
    stdscr.getch()

def opcion3(stdscr):
    stdscr.clear()
    stdscr.addstr(0, 0, "Has elegido la opcion 3")
    stdscr.addstr(1, 0, "Pulsa una tecla para volver al menu")
    stdscr.getch()

def salir(stdscr):
    seleccion = 0
    opciones = ["SI", "NO"]

    while True:
        stdscr.clear()
        stdscr.addstr(0, 0, "Realmente quieres salir?")
        stdscr.addstr(1, 0, "<-- Usar flechas → y ENTER -->")

        for i, op in enumerate(opciones):
            if i == seleccion:
                stdscr.addstr(3, i*5, op, curses.A_REVERSE)
            else:
                stdscr.addstr(3, i*5, op)

        tecla = stdscr.getch()

        if tecla == curses.KEY_LEFT and seleccion > 0:
            seleccion -= 1
        elif tecla == curses.KEY_RIGHT and seleccion < len(opciones)-1:
            seleccion += 1
        elif tecla == ord('\n'):
            return seleccion == 0   # True = salir

def listar(stdscr):
    ruta = Path.cwd() / "tienda"
    seleccion = 0

    while True:
        elementos = [ruta.parent] + sorted(ruta.iterdir())

        stdscr.clear()
        stdscr.addstr(0, 0, f"Listando: {ruta}")
        #Pinta en la pantalla los elementos
        for i, elemento in enumerate(elementos):
            nombre = "Volver" if elemento == ruta.parent else elemento.name
            if seleccion == i:
                stdscr.addstr(i+2, 0, nombre, curses.A_REVERSE)
            else:
                stdscr.addstr(i+2, 0, nombre)
        #Mostrar opciones de crear / editar / eliminar
        stdscr.addstr(len(elementos)+4,0,"Pulsa la tecla C para crear una nueva opcion")

        tecla = stdscr.getch()

        if tecla == curses.KEY_DOWN and seleccion < len(elementos)-1:
            seleccion += 1
        elif tecla == curses.KEY_UP and seleccion > 0:
            seleccion -= 1
        elif tecla == ord('c') or tecla == ord('C'):
            curses.endwin()
            subprocess.run(["bash ./scripts/crear-directorio.s"])
            curses.initscr()
            stdscr.getch()

        elif tecla == ord('\n'):
            elegido = elementos[seleccion]
            if elegido == ruta.parent:
                return
            elif elegido.is_dir():
                ruta = elegido
                seleccion = 0


def menu(stdscr):
    opciones = ["Opción 1","Opción 2", "Opción 3","Listar","Salir"]
    seleccion = 0

    while True:
        stdscr.clear()
        stdscr.addstr(0, 0, "MENÚ PRINCIPAL")



        for i, opcion in enumerate(opciones):
            if i == seleccion:
                stdscr.addstr(i+2, 0, opcion, curses.A_REVERSE)
            else:
                stdscr.addstr(i+2, 0, opcion)

        tecla = stdscr.getch()

        if tecla == curses.KEY_DOWN and seleccion < len(opciones)-1:
            seleccion += 1
        elif tecla == curses.KEY_UP and seleccion > 0:
            seleccion -= 1
        elif tecla == ord('\n'):
            if seleccion == 0:
                opcion1(stdscr)
            elif seleccion == 1:
                opcion2(stdscr)
            elif seleccion == 2:
                opcion3(stdscr)
            elif seleccion == 3:
                listar(stdscr)
            elif seleccion == 4:
                if salir(stdscr):
                    return

def main():
    curses.wrapper(menu)

if __name__ == '__main__':
    main()

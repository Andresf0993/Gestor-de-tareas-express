"""Gestor de Tareas Express: una lista de tareas sencilla para la terminal."""
from pathlib import Path

# Guarda el archivo de tareas en la carpeta principal del proyecto.
ARCHIVO_TAREAS = Path(__file__).resolve().parent.parent / "tareas.txt"


def cargar_tareas():
    """Lee las tareas guardadas. Si el archivo no existe, inicia una lista vacía."""
    tareas = []
    if not ARCHIVO_TAREAS.exists():
        return tareas

    with open(ARCHIVO_TAREAS, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.rstrip("\n")
            if linea.startswith("[x] "):
                tareas.append({"texto": linea[4:], "completada": True})
            elif linea.startswith("[ ] "):
                tareas.append({"texto": linea[4:], "completada": False})
    return tareas


def guardar_tareas(tareas):
    """Guarda cada tarea como una línea de texto."""
    with open(ARCHIVO_TAREAS, "w", encoding="utf-8") as archivo:
        for tarea in tareas:
            marca = "x" if tarea["completada"] else " "
            archivo.write(f"[{marca}] {tarea['texto']}\n")


def mostrar_tareas(tareas):
    """Muestra las tareas numeradas para que sea fácil escoger una."""
    if not tareas:
        print("Todavía no tienes tareas.")
        return

    print("\nMis tareas:")
    for numero, tarea in enumerate(tareas, start=1):
        marca = "X" if tarea["completada"] else " "
        print(f"{numero}. [{marca}] {tarea['texto']}")


def agregar_tarea(tareas):
    """Pide una tarea y la guarda si el texto no está vacío."""
    texto = input("Escribe la tarea: ").strip()
    if not texto:
        print("La tarea no puede quedar vacía.")
        return

    tareas.append({"texto": texto, "completada": False})
    guardar_tareas(tareas)
    print("Tarea agregada y guardada.")


def completar_tarea(tareas):
    """Marca como completada la tarea indicada por su número."""
    if not tareas:
        print("No hay tareas para completar.")
        return

    mostrar_tareas(tareas)
    respuesta = input("Número de la tarea completada: ").strip()
    if not respuesta.isdigit():
        print("Escribe un número de la lista.")
        return

    numero = int(respuesta)
    if numero < 1 or numero > len(tareas):
        print("Ese número no está en la lista.")
        return

    tarea = tareas[numero - 1]
    if tarea["completada"]:
        print("Esa tarea ya estaba completada.")
        return

    tarea["completada"] = True
    guardar_tareas(tareas)
    print("Tarea marcada como completada.")


def mostrar_menu():
    """Imprime las opciones disponibles."""
    print("\n=== Gestor de Tareas Express ===")
    print("1. Agregar una tarea")
    print("2. Ver mis tareas")
    print("3. Marcar una tarea como completada")
    print("4. Guardar tareas")
    print("0. Salir")


def main():
    """Mantiene el menú abierto hasta que la persona elige salir."""
    tareas = cargar_tareas()

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            agregar_tarea(tareas)
        elif opcion == "2":
            mostrar_tareas(tareas)
        elif opcion == "3":
            completar_tarea(tareas)
        elif opcion == "4":
            guardar_tareas(tareas)
            print("Tareas guardadas.")
        elif opcion == "0":
            guardar_tareas(tareas)
            print("¡Hasta luego! Tus tareas quedaron guardadas.")
            break
        else:
            print("Opción no válida. Elige 1, 2, 3, 4 o 0.")


# Esta condición ejecuta el menú solo cuando se abre este archivo directamente.
if __name__ == "__main__":
    main()

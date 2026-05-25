

estudiantes = []


def buscar_por_carne():
    carne = input("\nIngresa el número de carné que deseas buscar: ").strip()
    for est in estudiantes:
        if est[0] == carne:
            print(f"\nEncontré al estudiante! Aquí está su información:")
            print(f"  Carné   : {est[0]}")
            print(f"  Nombre  : {est[1]}")
            print(f"  Nota    : {est[2]:.2f}")
            print(f"  Carrera : {est[3]}")
            return
    print(f"\nHmm, no encontré a nadie con el carné '{carne}'. ¿Seguro que es ese número?")



def agregar_estudiante():
    print("\nPerfecto, vamos a registrar a un nuevo estudiante.")
    carne = input("¿Cuál es su número de carné? ").strip()

    for est in estudiantes:
        if est[0] == carne:
            print(f"Oops! Ya tenemos a alguien registrado con ese carné. No se puede duplicar.")
            return

    nombre = input("¿Cuál es su nombre completo? ").strip()

    while True:
        try:
            nota = float(input(f"¿Cuál es la nota final de {nombre}? (un número entre 0 y 100): "))
            if 0 <= nota <= 100:
                break
            print("Esa nota está fuera de rango. Tiene que ser entre 0 y 100.")
        except ValueError:
            print("Eso no parece un número. Intenta de nuevo.")

    carrera = input(f"¿En qué carrera está {nombre}? ").strip()

    estudiantes.append([carne, nombre, nota, carrera])
    print(f"\n¡Listo! {nombre} ha sido agregado al registro exitosamente.")



def eliminar_estudiante():
    carne = input("\n¿Cuál es el carné del estudiante que deseas eliminar? ").strip()
    for i in range(len(estudiantes)):
        if estudiantes[i][0] == carne:
            nombre = estudiantes[i][1]
            confirmacion = input(f"¿Estás seguro de que quieres eliminar a {nombre}? (s/n): ").strip().lower()
            if confirmacion == "s":
                estudiantes.pop(i)
                print(f"\n{nombre} ha sido eliminado del registro.")
            else:
                print("Operación cancelada. No se eliminó ningún estudiante.")
            return
    print(f"\nNo encontré a ningún estudiante con el carné '{carne}'.")



def mostrar_todos():
    if len(estudiantes) == 0:
        print("\nAún no hay estudiantes registrados. ¡El sistema está vacío!")
        return

    print(f"\nActualmente hay {len(estudiantes)} estudiante(s) registrado(s):\n")
    print(f"{'CARNÉ':<12} {'NOMBRE':<25} {'NOTA':>6}  {'CARRERA'}")
    print("-" * 65)
    for est in estudiantes:
        print(f"{est[0]:<12} {est[1]:<25} {est[2]:>6.2f}  {est[3]}")
    print("-" * 65)



def buscar_por_nombre():
    nombre_buscar = input("\n¿Qué nombre deseas buscar? ").strip().lower()
    encontrados = [est for est in estudiantes if nombre_buscar in est[1].lower()]

    if len(encontrados) == 0:
        print(f"\nNo encontré a nadie con ese nombre. Verifica que esté bien escrito.")
    elif len(encontrados) == 1:
        est = encontrados[0]
        print(f"\nEncontré a un estudiante que coincide:")
        print(f"  Carné: {est[0]} | Nombre: {est[1]} | Nota: {est[2]:.2f} | Carrera: {est[3]}")
    else:
        print(f"\nEncontré {len(encontrados)} estudiantes que coinciden con '{nombre_buscar}':")
        for est in encontrados:
            print(f"  Carné: {est[0]} | Nombre: {est[1]} | Nota: {est[2]:.2f} | Carrera: {est[3]}")


def modificar_nota():
    carne = input("\nIngresa el carné del estudiante al que deseas modificarle la nota: ").strip()
    for est in estudiantes:
        if est[0] == carne:
            print(f"\nEstudiante: {est[1]}")
            print(f"Nota actual: {est[2]:.2f}")

            while True:
                try:
                    nueva_nota = float(input("¿Cuál es la nueva nota? (0-100): "))
                    if 0 <= nueva_nota <= 100:
                        break
                    print("La nota debe estar entre 0 y 100.")
                except ValueError:
                    print("Eso no parece un número válido. Intenta de nuevo.")

            est[2] = nueva_nota
            print(f"\nPerfecto! La nota de {est[1]} ha sido actualizada a {nueva_nota:.2f}.")
            return
    print(f"\nNo encontré a ningún estudiante con el carné '{carne}'.")


def mostrar_promedio():
    if len(estudiantes) == 0:
        print("\nNo hay estudiantes registrados, así que no hay promedio que calcular.")
        return

    suma = 0
    for est in estudiantes:
        suma += est[2]
    promedio = suma / len(estudiantes)

    print(f"\nEl promedio general del curso es: {promedio:.2f}")

    if promedio >= 61:
        print("El grupo va bien en general. ¡Buen trabajo!")
    else:
        print("Parece que el grupo tiene dificultades. Puede ser bueno revisar los temas.")

    print(f"(Calculado sobre {len(estudiantes)} estudiante(s))")


def mostrar_menu():
    print("\n" + "=" * 45)
    print("   Bienvenido al Sistema de Estudiantes")
    print("   CC2005 - Algoritmos y Prog. Básica")
    print("=" * 45)
    print("  ¿Qué deseas hacer?")
    print()
    print("  1. Buscar estudiante por carné")
    print("  2. Agregar un nuevo estudiante")
    print("  3. Eliminar un estudiante")
    print("  4. Ver todos los estudiantes")
    print("  5. Buscar estudiante por nombre")
    print("  6. Modificar la nota de un estudiante")
    print("  7. Ver el promedio del curso")
    print("  8. Salir")
    print("=" * 45)


def main():
    print("\nHola! Bienvenido al sistema de gestión de estudiantes.")
    print("Aquí puedes administrar el registro del curso CC2005.")

    while True:
        mostrar_menu()
        opcion = input("\nElige una opción (1-8): ").strip()

        if opcion == "1":
            buscar_por_carne()
        elif opcion == "2":
            agregar_estudiante()
        elif opcion == "3":
            eliminar_estudiante()
        elif opcion == "4":
            mostrar_todos()
        elif opcion == "5":
            buscar_por_nombre()
        elif opcion == "6":
            modificar_nota()
        elif opcion == "7":
            mostrar_promedio()
        elif opcion == "8":
            print("\nHasta luego! Que tengas un buen día. 👋")
            break
        else:
            print("\nEsa opción no existe. Por favor elige un número del 1 al 8.")

        input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    main()
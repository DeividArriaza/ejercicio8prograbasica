
estudiantes = []

# Función para buscar estudiante por carné
def buscar_por_carne(carne):
    for estudiante in estudiantes:
        if estudiante[0] == carne:
            return estudiante
    return None

# Función para agregar estudiante
def agregar_estudiante():
    carne = input("Ingrese el número de carné: ")
    
    # Verificar si el carné ya existe
    if buscar_por_carne(carne) != None:
        print("Ya existe un estudiante con ese carné.")
        return

    nombre = input("Ingrese el nombre del estudiante: ")
    nota = float(input("Ingrese la nota final: "))
    carrera = input("Ingrese la carrera: ")

    estudiantes.append([carne, nombre, nota, carrera])

    print("Estudiante agregado correctamente.")

# Función para buscar estudiante por carné
def buscar_estudiante():
    carne = input("Ingrese el número de carné: ")

    estudiante = buscar_por_carne(carne)

    if estudiante != None:
        print("\n--- Información del estudiante ---")
        print("Carné:", estudiante[0])
        print("Nombre:", estudiante[1])
        print("Nota:", estudiante[2])
        print("Carrera:", estudiante[3])
    else:
        print("Estudiante no encontrado.")

# Función para eliminar estudiante
def eliminar_estudiante():
    carne = input("Ingrese el número de carné del estudiante a eliminar: ")

    estudiante = buscar_por_carne(carne)

    if estudiante != None:
        estudiantes.remove(estudiante)
        print("Estudiante eliminado correctamente.")
    else:
        print("Estudiante no encontrado.")

# Función para mostrar todos los estudiantes
def mostrar_estudiantes():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
    else:
        print("\n--- Lista de estudiantes ---")
        for estudiante in estudiantes:
            print("----------------------------")
            print("Carné:", estudiante[0])
            print("Nombre:", estudiante[1])
            print("Nota:", estudiante[2])
            print("Carrera:", estudiante[3])

# Función para buscar estudiante por nombre
def buscar_por_nombre():
    nombre = input("Ingrese el nombre del estudiante: ")

    encontrado = False

    for estudiante in estudiantes:
        if estudiante[1].lower() == nombre.lower():
            print("\n--- Información del estudiante ---")
            print("Carné:", estudiante[0])
            print("Nombre:", estudiante[1])
            print("Nota:", estudiante[2])
            print("Carrera:", estudiante[3])
            encontrado = True

    if not encontrado:
        print("Estudiante no encontrado.")

# Función para modificar nota
def modificar_nota():
    carne = input("Ingrese el número de carné: ")

    estudiante = buscar_por_carne(carne)

    if estudiante != None:
        nueva_nota = float(input("Ingrese la nueva nota: "))
        estudiante[2] = nueva_nota
        print("Nota actualizada correctamente.")
    else:
        print("Estudiante no encontrado.")

# Función para mostrar promedio del curso
def mostrar_promedio():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
    else:
        suma = 0

        for estudiante in estudiantes:
            suma += estudiante[2]

        promedio = suma / len(estudiantes)

        print("El promedio general del curso es:", promedio)

# Menú principal
while True:

    print("\n===== SISTEMA DE GESTIÓN DE ESTUDIANTES =====")
    print("1. Buscar estudiante por número de carné")
    print("2. Agregar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        buscar_estudiante()

    elif opcion == "2":
        agregar_estudiante()

    elif opcion == "3":
        eliminar_estudiante()

    elif opcion == "4":
        mostrar_estudiantes()

    elif opcion == "5":
        buscar_por_nombre()

    elif opcion == "6":
        modificar_nota()

    elif opcion == "7":
        mostrar_promedio()

    elif opcion == "8":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida. Intente nuevamente.")
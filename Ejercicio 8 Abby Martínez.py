#Universidad del Valle de Guatemala
#Sección 120
#EJERCICIO 7 
#261903
#ALEJANDRA ABIGAIL MARTINEZ MORALES
# Sistema de gestión de estudiantes usando listas dentro de listas

# Lista principal donde se almacenan todos los estudiantes
estudiantes = []

# Función para buscar estudiante por número de carné
def buscar_por_carne():
    carne = input("Ingrese el número de carné: ")
    encontrado = False  # Bandera para saber si se encontró
    
    # Recorrer la lista de estudiantes
    for est in estudiantes:
        if est[0] == carne:  # Comparar carné
            print("Estudiante encontrado:", est)
            encontrado = True  # Cambiar estado
    
    # Si no se encontró ningún estudiante
    if not encontrado:
        print("Estudiante no encontrado.")

# Función para agregar un nuevo estudiante
def agregar_estudiante():
    # Solicitar datos al usuario
    carne = input("Carné: ")
    nombre = input("Nombre: ")
    nota = float(input("Nota final: "))
    carrera = input("Carrera: ")

    # Agregar el estudiante como lista dentro de la lista principal
    estudiantes.append([carne, nombre, nota, carrera])
    print("Estudiante agregado correctamente.")

# Función para eliminar un estudiante por carné
def eliminar_estudiante():
    carne = input("Ingrese el carné a eliminar: ")
    encontrado = False  # Bandera de control
    
    # Recorrer la lista
    for est in estudiantes:
        if est[0] == carne:
            estudiantes.remove(est)  # Eliminar estudiante
            print("Estudiante eliminado.")
            encontrado = True
    
    # Si no se encontró
    if not encontrado:
        print("Estudiante no encontrado.")

# Función para mostrar todos los estudiantes
def mostrar_estudiantes():
    # Verificar si la lista está vacía
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
    else:
        # Recorrer e imprimir cada estudiante
        for est in estudiantes:
            print(est)

# Función para buscar estudiante por nombre
def buscar_por_nombre():
    nombre = input("Ingrese el nombre: ")
    encontrado = False
    
    # Recorrer la lista
    for est in estudiantes:
        # Comparar nombre ignorando mayúsculas/minúsculas
        if est[1].lower() == nombre.lower():
            print("Estudiante encontrado:", est)
            encontrado = True
    
    # Si no se encontró
    if not encontrado:
        print("Estudiante no encontrado.")

# Función para modificar la nota de un estudiante
def modificar_nota():
    carne = input("Ingrese el carné: ")
    encontrado = False
    
    # Buscar el estudiante
    for est in estudiantes:
        if est[0] == carne:
            # Solicitar nueva nota
            nueva_nota = float(input("Ingrese la nueva nota: "))
            est[2] = nueva_nota  # Actualizar nota
            print("Nota actualizada.")
            encontrado = True
    
    # Si no existe el estudiante
    if not encontrado:
        print("Estudiante no encontrado.")

# Función para calcular el promedio del curso
def promedio_curso():
    # Verificar si hay estudiantes
    if len(estudiantes) == 0:
        print("No hay estudiantes para calcular promedio.")
    else:
        suma = 0  # Acumulador
        
        # Sumar todas las notas
        for est in estudiantes:
            suma += est[2]
        
        # Calcular promedio
        promedio = suma / len(estudiantes)
        print("Promedio del curso:", promedio)

# Variable para controlar el menú
opcion = ""

# Ciclo principal del programa que se repite hasta que el usuario salga
while opcion != "8":
    
    # Mostrar menú
    print("\n--- MENÚ ---")
    print("1. Buscar estudiante por carné")
    print("2. Agregar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota")
    print("7. Mostrar promedio del curso")
    print("8. Salir")

    # Solicitar opción
    opcion = input("Seleccione una opción: ")

    # Ejecutar opción seleccionada
    if opcion == "1":
        buscar_por_carne()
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
        promedio_curso()
    elif opcion == "8":
        print("Saliendo del sistema...")
    else:
        print("Opción inválida.")
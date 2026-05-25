#Marianelly Hernández Gonzalez
#Algoritmos y programaci{on básica seccion 120
#EJERCICIO 8
#NIVEL  1/ BASE DE DATOS
estudiantes = [
    [25137, "Michelle Aguirre", 91, "Marketing y Business"],
    [26579, "Valeria Argueta", 87, "Química"],
    [26038, "Diego Argueta", 95, "Química"],
    [26103, "José Calzá", 89, "Mecatrónica"],
    [26178, "Johan Colorado", 93, "Química"],
    [26197, "Anna Custodio", 84, "Marketing y Business"],
    [26180, "Javier Escobar", 96, "Mecatrónica"],
    [26372, "Jordy Figueroa", 88, "Química"],
    [26135, "Ángel Galdámez", 90, "Química"],
    [26171, "Joshua García", 92, "Mecatrónica"]
]
#opciones solicitadas
#SISTEMA
opcion = 0

while opcion != 8:
    print("\nSISTEMA DE REGISTRO ACADÉMICO")
    print("1. Buscar estudiante por carné")
    print("2. Agregar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir")

    opcion = int(input("Selecciona una opción: "))
#Buscar estudiante por número de carné
    if opcion == 1:
        carne_buscar = int(input("Ingresa el carné: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado:")
                print(est)
                encontrado = True

        if not encontrado:
            print("No existe el estudiante")
#Agregar estudiante
    elif opcion == 2:
        ide = int(input("Carné: "))
        name = input("Nombre: ")
        grade = float(input("Nota: "))
        carrera = input("Carrera: ")

        estudiantes.append([ide, name, grade, carrera])
        print("Estudiante agregado")
#Eliminar estudiante
    elif opcion == 3:
        carne = int(input("Carné a eliminar: "))
        eliminado = False

        for est in estudiantes:
            if est[0] == carne:
                estudiantes.remove(est)
                eliminado = True
                print("Estudiante eliminado")
                break

        if not eliminado:
            print("No se encontró el estudiante")
#Mostrar todos los estudiantes
    elif opcion == 4:
        print("\nLISTADO:")
        for est in estudiantes:
            print(est)
#Buscar estudiante por nombre
    elif opcion == 5:
        nombre = input("Nombre a buscar: ").lower()
        encontrado = False

        for est in estudiantes:
            if nombre in est[1].lower():
                print(est)
                encontrado = True

        if not encontrado:
            print("No se encontró")
#Modificar la nota de un estudiante
    elif opcion == 6:
        carne = int(input("Carné del estudiante: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne:
                nueva = float(input("Nueva nota: "))
                est[2] = nueva
                print("Nota actualizada")
                encontrado = True

        if not encontrado:
            print("No existe el estudiante")
#Mostrar promedio del curso
    elif opcion == 7:
        if len(estudiantes) > 0:
            suma = 0
            for est in estudiantes:
                suma += est[2]

            promedio = suma / len(estudiantes)
            print("Promedio del curso:", promedio)
        else:
            print("No hay estudiantes")
#Salir del sistema
    elif opcion == 8:
        print("Saliendo del sistema")

    else:
        print("Opción inválida")
#FIN
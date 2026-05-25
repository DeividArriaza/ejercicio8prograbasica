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

opcion = 0

while opcion != 8:

    print("\nSISTEMA DE REGISTRO ACADÉMICO")
    print("1. Buscar estudiante por número de carné")
    print("2. Agregar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")

    opcion = int(input("\nSelecciona una opción: "))

    # OPCIÓN 1
    if opcion == 1:

        carne_buscar = int(input("Ingresa el número de carné: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_buscar:

                print("\nEstudiante encontrado")
                print("Carné:", est[0])
                print("Nombre:", est[1])
                print("Nota:", est[2])
                print("Carrera:", est[3])

                encontrado = True

        if encontrado == False:
            print("\nEl estudiante no está registrado")

    # OPCIÓN 2
    elif opcion == 2:

        carne = int(input("Ingresa el número de carné: "))
        nombre = input("Ingresa el nombre: ")
        nota = float(input("Ingresa la nota final: "))
        carrera = input("Ingresa la carrera: ")

        nuevo_estudiante = [carne, nombre, nota, carrera]

        estudiantes.append(nuevo_estudiante)

        print("\nEstudiante agregado correctamente")

    # OPCIÓN 3
    elif opcion == 3:

        carne_eliminar = int(input("Ingresa el número de carné del estudiante: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_eliminar:

                estudiantes.remove(est)

                print("\nEstudiante eliminado correctamente")

                encontrado = True

        if encontrado == False:
            print("\nEl estudiante no existe")

    # OPCIÓN 4
    elif opcion == 4:

        print("\nLISTA DE ESTUDIANTES")

        for est in estudiantes:

            print("----------------------------")
            print("Carné:", est[0])
            print("Nombre:", est[1])
            print("Nota:", est[2])
            print("Carrera:", est[3])

    # OPCIÓN 5
    elif opcion == 5:

        nombre_buscar = input("Ingresa el nombre del estudiante: ")
        encontrado = False

        for est in estudiantes:

            if est[1].lower() == nombre_buscar.lower():

                print("\nEstudiante encontrado")
                print("Carné:", est[0])
                print("Nombre:", est[1])
                print("Nota:", est[2])
                print("Carrera:", est[3])

                encontrado = True

        if encontrado == False:
            print("\nEl estudiante no está registrado")

    # OPCIÓN 6
    elif opcion == 6:

        carne_modificar = int(input("Ingresa el número de carné: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_modificar:

                nueva_nota = float(input("Ingresa la nueva nota: "))

                est[2] = nueva_nota

                print("\nNota modificada correctamente")

                encontrado = True

        if encontrado == False:
            print("\nEl estudiante no existe")

    # OPCIÓN 7
    elif opcion == 7:

        suma = 0

        for est in estudiantes:

            suma = suma + est[2]

        promedio = suma / len(estudiantes)

        print("\nEl promedio general del curso es:", round(promedio, 2))

    # OPCIÓN 8
    elif opcion == 8:

        print("\nSaliendo del sistema...")

    # OPCIÓN INVÁLIDA
    else:

        print("\nOpción no válida")
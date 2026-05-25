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
    print("1. Buscar estudiante por su carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")

    opcion = int(input("Selecciona una opción: "))

    
    if opcion == 1:

        carne_buscar = int(input("Ingresa el # de carné del estudiante: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne_buscar:
                print("\n¡Estudiante encontrado!")
                print("CARNÉ:", est[0])
                print("NOMBRE:", est[1])
                print("NOTA:", est[2])
                print("CARRERA:", est[3])
                encontrado = True

        if encontrado == False:
            print("\nEl estudiante no está inscrito.")

    
    elif opcion == 2:

        ide = int(input("Ingrese el número de carné: "))
        name = input("Ingrese el nombre del estudiante: ")
        grade = float(input("Ingrese la nota del estudiante: "))
        carrera = input("Ingrese la carrera del estudiante: ")

        new_list = [ide, name, grade, carrera]

        estudiantes.append(new_list)

        print("\nEstudiante agregado correctamente.")

    
    elif opcion == 3:

        carne_eliminar = int(input("Ingrese el carné del estudiante a eliminar: "))
        eliminado = False

        for est in estudiantes:
            if est[0] == carne_eliminar:
                estudiantes.remove(est)
                eliminado = True
                print("\nEstudiante eliminado correctamente.")

        if eliminado == False:
            print("\nNo se encontró el estudiante.")

    
    elif opcion == 4:

        print("\nLISTA DE ESTUDIANTES")

        for est in estudiantes:
            print("--------------------------------")
            print("CARNÉ:", est[0])
            print("NOMBRE:", est[1])
            print("NOTA:", est[2])
            print("CARRERA:", est[3])

    
    elif opcion == 5:

        nombre_buscar = input("Ingrese el nombre del estudiante: ")
        encontrado = False

        for est in estudiantes:
            if est[1].lower() == nombre_buscar.lower():

                print("\n¡Estudiante encontrado!")
                print("CARNÉ:", est[0])
                print("NOMBRE:", est[1])
                print("NOTA:", est[2])
                print("CARRERA:", est[3])

                encontrado = True

        if encontrado == False:
            print("\nNo se encontró el estudiante.")

    
    elif opcion == 6:

        carne_modificar = int(input("Ingrese el carné del estudiante: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_modificar:

                nueva_nota = float(input("Ingrese la nueva nota: "))
                est[2] = nueva_nota

                print("\nNota modificada correctamente.")
                encontrado = True

        if encontrado == False:
            print("\nNo se encontró el estudiante.")

    
    elif opcion == 7:

        suma = 0

        for est in estudiantes:
            suma += est[2]

        promedio = suma / len(estudiantes)

        print("\nEl promedio del curso es:", promedio)

    
    elif opcion == 8:

        print("\nSaliendo del programa...")

    else:
        print("\nOpción inválida.")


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
    print("2. Agregar a un estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")

    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:
        carne_buscar = int(input("Ingrese el # de carné del estudiante a buscar: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado!")
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True

        if encontrado == False:
            print("\nEl estudiante no está inscrito en este curso")

    elif opcion == 2:
        ide = int(input("Ingrese el número de carné del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input("Ingrese la carrera del nuevo estudiante: ")

        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)

        print(estudiantes)

    elif opcion == 3:
        carne_eliminar = int(input("Ingrese el # de carné del estudiante a eliminar: "))
        eliminado = False

        for est in estudiantes:
            if est[0] == carne_eliminar:
                estudiantes.remove(est)
                print("Estudiante eliminado correctamente")
                eliminado = True

        if eliminado == False:
            print("No se encontró el estudiante")

    elif opcion == 4:
        print("\nLISTADO DE ESTUDIANTES!")
        for est in estudiantes:
            print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])

    elif opcion == 5:
        nombre_buscar = input("Ingrese el nombre del estudiante a buscar: ")
        encontrado = False

        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("Estudiante encontrado!")
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True

        if encontrado == False:
            print("No se encontró el estudiante")

    elif opcion == 6:
        carne_mod = int(input("Ingrese el # de carné del estudiante: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne_mod:
                nueva_nota = float(input("Ingrese la nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada correctamente")
                encontrado = True

        if encontrado == False:
            print("No se encontró el estudiante")

    elif opcion == 7:
        suma = 0

        for est in estudiantes:
            suma = suma + est[2]

        promedio = suma / len(estudiantes)

        print("El promedio del curso es: ", promedio)
    
 
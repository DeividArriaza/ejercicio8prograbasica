""""
Ejercicio 8
Algoritmos y programación sección 120
Sahily Hernández"""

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
while opcion != 5:
    print("\nSistema de registro académico")
    print("1. Buscar estudiante por su carné")
    print("2. Agregar estudiate")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar el promedio del curso")
    print("8. Salir del programa")

    opcion = int(input("Selecciona una opción: "))
    if opcion == 1:
        carne_buscar = int(input("Ingresa el número de carné del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("SE HA ENCONTRADO EL CARNÉ")
                print("Carné: ", est[0], "Nombre: ", est[1], "Nota:", est[2], "Carrera", est[3])
                encontrado = True


        if encontrado == False:
            print("Estudiante no está inscrito en este curso.")
    elif opcion == 2:
        ID = int(input("Ingrese el número de carné del nuevo estudiante: "))
        name = input("Ingrese el nombre del nuevo estudiante: ")
        nota = float(input("Ingrese la nota del nuevo estudiante: "))
        carrera = input("Ingrese la carrera del estudiante: ")
        new_list = [ID, name, nota, carrera]
        estudiantes.append(new_list)
        print(estudiantes)

    elif opcion == 3:
        carne_buscar = int(input("Ingresa el número de carné del estudiante a eliminar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("SE HA ENCONTRADO EL CARNÉ")
                print("Carné: ", est[0], "Nombre: ", est[1], "Nota:", est[2], "Carrera", est[3])
                numestudiantes = estudiantes.index(carne_buscar)
                encontrado = True
                estudiantes.remove(numestudiantes)

        if encontrado == False:
            print("Estudiante no está inscrito en este curso.")

    elif opcion ==4:
        print("Listado de estudiantes:")
        for est in estudiantes: 
            print("Carné: ", est[0], "Nombre: ", est[1], "Nota:", est[2], "Carrera", est[3])

    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante a buscar: ")
        encontrado = False
        
        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("SE HA ENCONTRADO EL NOMBRE")
                print("Carné: ", est[0], "Nombre: ", est[1], "Nota:", est[2], "Carrera", est[3])
                encontrado = True


        if encontrado == False:
            print("Estudiante no está inscrito en este curso.")
    elif opcion == 5:
        print("Saliendo del programa.")
        
        

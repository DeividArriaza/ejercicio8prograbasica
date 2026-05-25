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

    print("\n===== SISTEMA DE REGISTRO ACADÉMICO =====")
    print("1. Buscar estudiante por carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")

    opcion = int(input("Selecciona una opción: "))

    # BUSCAR POR CARNÉ
    if opcion == 1:

        carne_buscar = int(input("Ingresa el carné del estudiante: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_buscar:

                print("\nESTUDIANTE ENCONTRADO")
                print("CARNÉ:", est[0])
                print("NOMBRE:", est[1])
                print("NOTA:", est[2])
                print("CARRERA:", est[3])

                encontrado = True

        if encontrado == False:
            print("El estudiante no está registrado.")

    # AGREGAR ESTUDIANTE
    elif opcion == 2:

        carne = int(input("Ingresa el número de carné: "))
        nombre = input("Ingresa el nombre: ")
        nota = float(input("Ingresa la nota final: "))
        carrera = input("Ingresa la carrera: ")

        nuevo_estudiante = [carne, nombre, nota, carrera]

        estudiantes.append(nuevo_estudiante)

        print("Estudiante agregado correctamente.")

    # ELIMINAR ESTUDIANTE
    elif opcion == 3:

        carne_eliminar = int(input("Ingresa el carné del estudiante a eliminar: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_eliminar:

                estudiantes.remove(est)

                print("Estudiante eliminado correctamente.")

                encontrado = True

        if encontrado == False:
            print("El estudiante no existe.")

    # MOSTRAR TODOS
    elif opcion == 4:

        print("\n===== LISTADO DE ESTUDIANTES =====")

        for est in estudiantes:

            print("--------------------------------")
            print("CARNÉ:", est[0])
            print("NOMBRE:", est[1])
            print("NOTA:", est[2])
            print("CARRERA:", est[3])

    # BUSCAR POR NOMBRE
    elif opcion == 5:

        nombre_buscar = input("Ingresa el nombre del estudiante: ")
        encontrado = False

        for est in estudiantes:

            if est[1].lower() == nombre_buscar.lower():

                print("\nESTUDIANTE ENCONTRADO")
                print("CARNÉ:", est[0])
                print("NOMBRE:", est[1])
                print("NOTA:", est[2])
                print("CARRERA:", est[3])

                encontrado = True

        if encontrado == False:
            print("El estudiante no fue encontrado.")

    # MODIFICAR NOTA
    elif opcion == 6:

        carne_modificar = int(input("Ingresa el carné del estudiante: "))
        encontrado = False

        for est in estudiantes:

            if est[0] == carne_modificar:

                nueva_nota = float(input("Ingresa la nueva nota: "))

                est[2] = nueva_nota

                print("Nota modificada correctamente.")

                encontrado = True

        if encontrado == False:
            print("El estudiante no existe.")

    # MOSTRAR PROMEDIO
    elif opcion == 7:

        suma = 0

        for est in estudiantes:

            suma = suma + est[2]

        promedio = suma / len(estudiantes)

        print("El promedio general del curso es:", promedio)

    # SALIR
    elif opcion == 8:

        print("Saliendo del programa...")

    else:
        print("Opción inválida.")
    
                 
                
                 
                
         

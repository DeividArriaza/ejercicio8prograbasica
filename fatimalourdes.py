#ALGORITMOS Y PROGRAMACION BASICA
#Fatima Lourdes Herrera Sandoval 261798
#seccion 120
#Ejercicio 8
#Lista de estudiantes
#en este proyecto se encutra un programa caoaz de encontrar los daos de estudiantes.

# lista de estudiantes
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

while True:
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

    if opcion == 1:
        carne = int(input("Ingresa el número de carné: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne:
                print("\nEstudiante encontrado")
                print("Carné:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True

        if not encontrado:
            print("El estudiante no existe")

    elif opcion == 2:
        carne = int(input("Ingresa el carné: "))
        nombre = input("Ingresa el nombre: ")
        nota = float(input("Ingresa la nota: "))
        carrera = input("Ingresa la carrera: ")

        estudiantes.append([carne, nombre, nota, carrera])
        print("Estudiante agregado correctamente")

    elif opcion == 3:
        carne = int(input("Ingresa el carné a eliminar: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne:
                estudiantes.remove(est)
                print("Estudiante eliminado")
                encontrado = True
                break

        if not encontrado:
            print("Estudiante no encontrado")

    elif opcion == 4:
        for est in estudiantes:
            print("Carné:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])

    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre: ").lower()
        encontrado = False

        for est in estudiantes:
            if est[1].lower() == nombre_buscar:
                print("Carné:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True

        if not encontrado:
            print("No se encontró el estudiante")

    elif opcion == 6:
        carne = int(input("Ingresa el carné: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne:
                nueva_nota = float(input("Ingresa la nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada")
                encontrado = True

        if not encontrado:
            print("Estudiante no encontrado")

    elif opcion == 7:
        suma = 0
        for est in estudiantes:
            suma += est[2]

        promedio = suma / len(estudiantes)
        print("Promedio del curso:", promedio)

    elif opcion == 8:
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida")
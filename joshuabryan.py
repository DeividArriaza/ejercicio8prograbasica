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
    print("\n sistema de registro académico")
    print("1. buscar estudiante por su carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. salir del programa")
    
    opcion = int(input("Selecciona una opción: "))
    
    if opcion == 1:
        carne_buscar = int(input("ingresa el número de carné del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("\nEstudiante encontrado!")
                print("CARNÉ:", est[0], "NOMBRE:", est[1], "NOTA:", est[2], "CARRERA:", est[3])
                encontrado = True
            
        if encontrado == False:
            print("\n El estudiante no está inscrito en este curso")
            
    elif opcion == 2:
        ide = int(input("Ingresa el número de carné del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input("Ingresa carrera del nuevo estudiante: ")
        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)
        print("Estudiante agregado correctamente")
    
    elif opcion == 3:
        ide = int(input("Ingresa el número de carné del estudiante a eliminar: "))
        eliminado = False

        for est in estudiantes:
            if est[0] == ide:
                estudiantes.remove(est)
                eliminado = True

        if eliminado:
            print("Estudiante eliminado correctamente")
        else:
            print("No se encontró el estudiante")
         
    elif opcion == 4:
        print("\nLISTADO DE ESTUDIANTES")
        for est in estudiantes:
            print("CARNÉ ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
    
    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante: ")
        encontrado = False

        for est in estudiantes:
            if est[1].lower() == nombre_buscar.lower():
                print("\nEstudiante encontrado!")
                print("CARNÉ:", est[0], "NOMBRE:", est[1], "NOTA:", est[2], "CARRERA:", est[3])
                encontrado = True
        
        if encontrado == False:
            print("No se encontró el estudiante")

    elif opcion == 6:
        ide = int(input("Ingresa el número de carné del estudiante: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == ide:
                nueva_nota = float(input("Ingresa la nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada correctamente")
                encontrado = True
        
        if encontrado == False:
            print("No se encontró el estudiante")

    elif opcion == 7:
        suma = 0
        contador = 0

        for est in estudiantes:
            suma = suma + est[2]
            contador = contador + 1

        if contador > 0:
            promedio = suma / contador
            print("El promedio del curso es:", promedio)
        else:
            print("No hay estudiantes registrados")

    elif opcion == 8:
        print("Saliendo del programa")

    else:
        print("Opción inválida")

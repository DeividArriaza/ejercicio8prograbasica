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
    print("\nSISTEMA DE REGISTRO ACADEMICO")
    print("1. Buscar estudiante por carnet")
    print("2. Agregar un nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")
    
    opcion = int(input("Selecciona una opcion: "))
    
    if opcion == 1:
        carnet_buscar = int(input("Ingresa el Carnet: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carnet_buscar:
                print("\nEstudiante encontrado: ")
                print("Carnet:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True
        if encontrado == False:
            print("\nEstudiante no encontrado.")
    
    elif opcion == 2:
        ide = int(input("Ingrese el numero de carnet del nuevo estudiante: "))
        name = input("Ingrese el nombre del nuevo estudiante: ")
        grade = float(input("Ingrese la nota del nuevo estudiante: "))
        degree = input("Ingresa la carrera del nuevo estudiante: ")
        new_list = [ide, name, grade, degree]
        estudiantes.append(new_list)
        print("Estudiante ", name, "agregado")
    
    elif opcion == 3:
        carnet_buscar = int(input("Ingresa el Carnet del estudiante que deseas eliminar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carnet_buscar:
                print("\nEstudiante encontrado: ", est[1], ", se ha eliminado")
                estudiantes.remove(est)
                encontrado = True
                
        if encontrado == False:
            print("\nEstudiante no encontrado.")
    
    elif opcion == 4:
        print("\nListado de estudiantes: ")
        for est in estudiantes:
              print("Carnet:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
    
    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante: ")
        encontrado = False
        
        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("\nEstudiante encontrado: ")
                print("Carnet:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True
        if encontrado == False:
            print("\nEstudiante no encontrado.")
    
    elif opcion == 6:
        carnet_buscar = int(input("Ingresa el Carnet del estudiante a modificar: "))
        encontrado = False
         
        for est in estudiantes:
            if est[0] == carnet_buscar:
                print("\nEstudiante encontrado: ", est[1], ", Nota: ", est[2])
                new_grade = int(input("Ingresa la nueva nota: "))
                est[2] = new_grade
                print("Carnet:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True
                
        if encontrado == False:
            print("\nEstudiante no encontrado.")
    elif opcion == 7:
        suma = 0
        for est in estudiantes:
            suma = suma + est[2]
        cantidad_de_estu = len(estudiantes)
        promedio = suma / cantidad_de_estu
        print("El promedio es: ", promedio)
    elif opcion == 8:
        print("Saliendo del programa.")
        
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
    print("1. Buscar estudiante por carnet")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")
    
    opcion = int(input("Selecciona una opción: "))
    
    if opcion == 1:
        carne_buscar = int(input("Ingresa el número de carné del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("\nEstudiante encontrado")
                print("Carné:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True
                break
        
        if not encontrado:
            print("\nEl estudiante no está inscrito en el curso")
            
    elif opcion == 2:
        ide = int(input("Ingresa el número de carné del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input("Ingresa la carrera del nuevo estudiante: ")
        
        estudiantes.append([ide, name, grade, carrera])
        print("Estudiante agregado correctamente")
    
    elif opcion == 3:
        carne_eliminar = int(input("Ingresa el número de carné del estudiante a eliminar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_eliminar:
                estudiantes.remove(est)
                print("Estudiante eliminado correctamente")
                encontrado = True
                break
        
        if not encontrado:
            print("El estudiante no está en la lista")

    elif opcion == 4:
        print("\nListado de estudiantes:")
        for est in estudiantes:
            print("Carné:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
    
    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante: ").lower()
        encontrado = False
        
        for est in estudiantes:
            if est[1].lower() == nombre_buscar:
                print("\nEstudiante encontrado")
                print("Carné:", est[0], "Nombre:", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True
        
        if not encontrado:
            print("Estudiante no encontrado")

    elif opcion == 6:
        carne_modificar = int(input("Ingresa el número de carné del estudiante: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_modificar:
                nueva_nota = float(input("Ingresa la nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada correctamente")
                encontrado = True
                break
        
        if not encontrado:
            print("Estudiante no encontrado")

    elif opcion == 7:
        if len(estudiantes) > 0:
            suma = 0
            for est in estudiantes:
                suma += est[2]
            
            promedio = suma / len(estudiantes)
            print("Promedio del curso:", promedio)
        else:
            print("No hay estudiantes registrados")

    elif opcion == 8:
        print("Saliendo del programa.")
        
    else:
        print("Opción ingresada NO es válida")
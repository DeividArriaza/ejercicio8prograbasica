estudiantes = [
    [25137, "Michelle Aguirre", 91, "Marketing y Business"],
    [26579, "Valeria Argueta", 87, "Química"],
    [26038, "Diego Argueta", 95, "Química"],
    [26103, "José Calzá", 89, "Mecatrónica"],
    [26178, "Johan Colorado", 93, "Química"],
    [26197, "Anna Custodio", 84, "Marketing y Business"],
    [26180, "Javier Escobar", 96, "Mecatrónica"],
    [26372, "Jhordy Figueroa", 88, "Química"],
    [26135, "Ángel Galdámez", 90, "Química"],
    [26171, "Joshua García", 92, "Mecatrónica"]
]

opcion = 0

while opcion != 5:
    print("\nSISTEMA DE REGRISTRO ACADEMICO")
    print("1. Buscar estudiante por no. de carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre y apellido")
    print("6. Modificar nota de estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")

    opcion = int(input("\nSELECCIONA UNA OPCIÓN: "))
    
    if opcion ==1:
        carne_buscar = int(input("Ingresa el no. de carné: "))
        encontrado = False
        
        for est in estudiantes:
            if (est[0]) == carne_buscar:
                print("\nEstudiante encontrado")
                print("CARNÉ:", est[0], "NOMBRE:", est[1], "NOTA:", est[2], "CARRERA:", est[3])
                encontrado = True
        
        if encontrado == False:
            print("\nEstudiante no encontrado")
        
    elif opcion == 2:
        ide = int(input("Ingresa el no. de carné del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = input("Ingresa la nota del nuevo estudiante: ")
        carrera = input("Ingresa la carrera del nuevo estudiante: ")
        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)
        print(estudiantes)
    
    elif opcion == 3:
        carne = int(input("Ingrese el carné del estudiante que va a eliminar: "))
        encontrado = False
        
        for est in estudiantes:
            if (est[0]) == carne:
                estudiantes.remove(est)
                print("Estudiante eliminado correctamente")
                encontrado = True
                
        if encontrado == False:
            print("\nEstudiante no encontrado")
        
        
    elif opcion == 4:
        print("\n Listado de estudiantes")
        for est in estudiantes:
            print("CARNÉ:", est[0], "NOMBRE:", est[1], "NOTA:", est[2], "CARRERA:", est[3])
            
    elif opcion == 5:
        nombre_buscar = input("Ingrese el nombre del estudiante a buscar: ")
        encontrado = False

        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("Estudiante encontrado")
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True

        if encontrado == False:
            print("Estudiante no encontrado")
    
    elif opcion == 6:
        carne = int(input("Ingrese el no. de carné: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carne:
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
    
            
    elif opcion == 8:
        print("SALIENDO DEL PROGRAMA")
            

            
        
                

             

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
    print("\nSISTEMA DE REGISTRO ACADEMICO")
    print("1. Buscar estudiante por su carne")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del programa")
    
    opcion = int(input("Selecciona una opcion:  "))
    
    if opcion == 1:
        carne_buscar = int(input("Ingresa el numero de carne del estudiante al buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante Encontrado!")
                print("Carne: " , est[0], "Nombre: ", est[1], "Nota: ", est[2], "Carrera: " , est[3])
                encontrado = True
                
        if encontrado == False:
            print("\n El estudiante no esta inscrito en este curso")
            
    elif opcion == 2:
        ide = int(input("Ingresa el numero de carne del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input("Ingresa la carrera del nuevo estudiante: ")
        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)
        print(estudiantes)
        
    elif opcion == 3:
        carne_eliminar = int(input("Ingresa el numero de carne del estudiante a eliminar: "))
        eliminado = False
        
        for i in range(len(estudiantes)):
            if estudiantes[i][0] == carne_eliminar:
                estudiantes.pop(i)   
                print("Estudiante eliminado correctamente")
                eliminado = True
                break
        
        if eliminado == False:
            print("El estudiante no fue encontrado")
    
    elif opcion == 4:
        print("\nLISTADO DE ESTUDIANTES!")
        for est in estudiantes:
            print("Carne: " , est[0], "Nombre: ", est[1], "Nota: ", est[2], "Carrera: " , est[3])
    
    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante: ")
        encontrado = False
        
        for est in estudiantes:
            if est[1].lower() == nombre_buscar.lower():
                print("Estudiante Encontrado!")
                print("Carne: " , est[0], "Nombre: ", est[1], "Nota: ", est[2], "Carrera: " , est[3])
                encontrado = True
        
        if encontrado == False:
            print("El estudiante no fue encontrado")
    
    elif opcion == 6:
        carne_mod = int(input("Ingresa el numero de carne del estudiante: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_mod:
                nueva_nota = float(input("Ingresa la nueva nota: "))
                est[2] = nueva_nota   
                print("Nota actualizada correctamente")
                encontrado = True
        
        if encontrado == False:
            print("El estudiante no fue encontrado")
    
    elif opcion == 7:
        suma = 0
    
        for est in estudiantes:
            suma += est[2]
    
        promedio = suma / len(estudiantes)
        print("El promedio del curso es:", promedio)
    
    elif opcion == 8:
        print("Saliendo del sistema...")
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
                print("Estudiante encontrado")
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no esta inscrito en este curso")
            
    elif opcion == 2:
        ide = int(input("ingresa el número de carné del nuevo estudiante: "))
        name = input("ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input("ingresa la carrera del nuevo estudiante: ")
        new_List = [ide, name, grade, carrera]
        estudiantes.append(new_List)
        print(estudiantes)
        
    elif opcion == 3:
        ide = int(input("ingresa el número de carné del estudiante a eliminar: "))
        eliminado = False

        for est in estudiantes:
            if est[0] == ide:
                estudiantes.remove(est)
                print("Estudiante eliminado")
                eliminado = True
                break
        
        if eliminado == False:
            print("El estudiante no fue encontrado")
        
    elif opcion == 4:
        for est in estudiantes:
            print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
            
    elif opcion == 5:
        nombre = input("ingresa el nombre del estudiante a buscar: ")
        encontrado = False

        for est in estudiantes:
            if nombre.lower() in est[1].lower():
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True

        if encontrado == False:
            print("El estudiante no fue encontrado")
    
    elif opcion == 6:
        ide = int(input("ingresa el número de carné del estudiante: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == ide:
                nueva_nota = float(input("ingresa la nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada")
                encontrado = True
        
        if encontrado == False:
            print("El estudiante no fue encontrado")
    
    elif opcion == 7:
        if len(estudiantes) > 0:
            suma = 0
            for est in estudiantes:
                suma += est[2]
            
            promedio = suma / len(estudiantes)
            print("El promedio del curso es:", promedio)
        else:
            print("No hay estudiantes registrados")
   
    elif opcion == 8:
        print("Saliendo del programa")
    
    else:
        print("La opción ingresada no esta dentro del programa")
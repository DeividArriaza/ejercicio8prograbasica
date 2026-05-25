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
    print("\nSistema de Registro Academico")
    print("1. Buscar estudiante por su carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Salir del programa")
    
    opcion = int(input("Selecciona una opcion:"))
    
    if opcion == 1:
        carne_buscar = int(input("Ingresa el # de carnet del estudiante a buscar:"))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado!")
                print("CARNET:",est[0], "Nombre:", est[1], "Nota:", est[2],"Carrera:", est[3])
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no esta inscrito en este curso")
            
    elif opcion == 2:
        ide = int(input("Ingresa el numero de carnet del nuevo estudiante:"))
        name = input("Ingresa el nombre del nuevo estudiante:")
        grade = float(input("Ingresa la nota del nuevo estudiante:"))
        carrera = input("Ingresa la carrera del nuevo estudiante:")
        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)
        print(estudiantes)
    
    elif opcion == 3:
        carne_buscar = int(input("Ingresa el # de carnet del estudiante a eliminar: "))
        encontrado = False
        for est in estudiantes:
            if est[0] == carne_buscar:
                estudiantes.remove(est)
                print("Estudiante eliminado correctamente.")
                encontrado = True
                if encontrado == False:
                    print("El estudiante no está inscrito en este curso.")
        
    elif opcion == 4:
        print("\nListado de estudiantes!")
        for est in estudiantes:
            print("CARNET:",est[0], "Nombre:", est[1], "Nota:", est[2],"Carrera:", est[3])
            
    elif opcion == 5:
        nombre_buscar = str(input("Ingresa el nombre del estudiante para buscarlo:"))
        encontrado = False
        
        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("Estudiante encontrado!")
                print("CARNET:",est[0], "Nombre:", est[1], "Nota:", est[2],"Carrera:", est[3])
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no esta inscrito en este curso")
    
    elif opcion == 6:
        carne_buscar = int(input("Ingresa el # de carnet del estudiante: "))
        encontrado = False
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado:")
                print("CARNET:", est[0], "Nombre:", est[1], "Nota actual:", est[2], "Carrera:", est[3])
                nueva_nota = float(input("Ingresa la nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada correctamente.")
                encontrado = True
                if encontrado == False:
                    print("El estudiante no está inscrito en este curso.")
                
    elif opcion == 7:
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados.")
        else:
            suma = 0
            for est in estudiantes:
                suma += est[2]
                promedio = suma / len(estudiantes)
                print("El promedio de notas del grupo es:", promedio)
                
    elif opcion == 8:
        print("Saliendo del programa")
        
        
    

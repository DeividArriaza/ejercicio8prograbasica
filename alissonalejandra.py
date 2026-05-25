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
opción= 0

while opción != 5:
    print("\SISTEMA DE REGISTRO ACADÉMICO")
    print("1, Buscar estudiante por su carné")
    print("2,  Agregar nuevo estudiante")
    print("3, Eliminar a un estudiante")
    print("4, Mostrar todos los estudiantes")
    print("5, Buscar estudiante por su nombre")
    print("6, Modificra promedio del curso")
    print("7, Mostrar promedio del curso")
    print("8, Salir del sistema")
    
    opción = int(input("Selecciona una opción: "))
    
    if opción == 1:
        carne_buscar = int(input("Ingresa el # de carné del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado")
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True
                
        if encontrado == False:
            print("Estudiante no encontrado.")
            
    elif opción == 2:
        ide= int(input("Ingresa el número de carné del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input("Ingresa la carrera del nuevo estudiante: ")
        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)
        print(estudiantes)
        
    elif opción == 3:
        carne_buscar = int(input("Ingresa el # de carné del estudiante que desea elminar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante existente")
                estudiantes.remove(est)
                print("Estudiante eliminado")
   
    elif opción == 4:
        print("\nLISTADO DE ESTUDIANTES!")
        for est in estudiantes:
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
  
    elif opción == 5:
        nombre_buscar = str(input("Ingresa el nombre del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("Estudiante encontrado")
                print("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est[2], "CARRERA: ", est[3])
                encontrado = True
                
    elif opción == 6:
        carne_buscar = int(input("Ingresa el # de carné del estudiante del que desea modificar la nota: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado")
                print("Nota actual:", est[2])


                nueva_nota = float(input("Ingresa la nueva nota del estudiante: "))
                est[2] = nueva_nota
                
                print("Nota modificada correctamente")
                encontrado = True
        if encontrado == False:
            print("Estudiante no encontrado")
            
    elif opción == 7:
    suma = 0

    for est in estudiantes:
        suma += est[2]

    promedio = suma / len(estudiantes)

    print("El promedio general del curso es:", promedio)

    elif opción == 8:
        print ("Saliendo del programa.")
        

            
            
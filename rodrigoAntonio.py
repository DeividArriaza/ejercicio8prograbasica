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


opcion=0
while opcion != 8: 
    print("\nSISTEMA DE REGISTRO ACADEMICO")
    print("1. buscar estudiante por su carné")
    print("2. Agregar nueve estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")


    opcion = int(input("Escoge: "))
    
    if opcion == 1:
        carne_buscar = int(input("¿Cual é el No.?: "))
        encontrado =  False

        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante Encontrado")
                print("Carné: ", est[0], "\nNombre: ", est[1],"\nNota: ",est[2],"\nCarrera: ", est[3])
                encontrado = True
        
        if encontrado == False:
            print("\nEstudiante no ta en el curso")

    elif opcion == 8:
        print("\n")
        print("Orale")

    elif opcion == 2:
        print("\n")
        ide = int(input("Dame el nuevo carne:"))
        name= input("Dame il nome: ")
        grade = float(input("La nota: "))
        carrera = str(input("La carrera: "))
        new_list = [ide, name, grade, carrera]
        
        estudiantes.append(new_list)
        print(estudiantes)
        print("Se agrego al nuevo estudiante correctamente")

    elif opcion == 4:
        print("\n")
        print("Listado de estudiantes")
        for est in estudiantes:
            print("Carné: ", est[0], "Nombre: ", est[1],"Nota: ",est[2],"Carrera: ", est[3])

    elif opcion == 3:
        print("\nA mochar gente")
        carne = int(input("A quien mataremos hoy (carne): ",))
        estudiantes.pop(carne)
        print(estudiantes)

    elif opcion == 5:
        print("\nBuscador por nombre")
        nume = input("A quien buscas: ")

        if nume == "Michelle Aguirre":
            print(estudiantes[0])

        if nume == "Valeria Argueta":
            print(estudiantes[1])

        if nume == "Diego Argueta":
            print(estudiantes[2])
        
        if nume == "José Calzá":
            print(estudiantes[3])
        
        if nume == "Johan Colorado":
            print(estudiantes[4])
        
        if nume == "Anna Custodio":
            print(estudiantes[5])

        if nume == "Javier Escobar":
            print(estudiantes[6])
        
        if nume == "Jordy Figueroa":
            print(estudiantes[7])
        
        if nume == "Ángel Galdámez":
            print(estudiantes[8])
        
        if nume == "Joshua García":
            print(estudiantes[9])

    elif opcion == 7:
        promedio = int(((estudiantes[0][2]) + (estudiantes[1][2]) + (estudiantes[2][2]) + (estudiantes[3][2]) + (estudiantes[4][2]) + (estudiantes[5][2]) + (estudiantes[6][2]) + (estudiantes[7][2]) + (estudiantes[8][2]) + (estudiantes[9][2]))/10)
        print("\nPromedio: ", promedio)

    elif opcion == 6:

        print("\nBuscador por nombre")
        nume = input("A quien le cambiaras la nota: ")

        if nume == "Michelle Aguirre":
            nota = int(input("Nueva nota: "))
            estudiantes[0][2] = nota
            print(estudiantes[0])
            
        if nume == "Valeria Argueta":
            nota = int(input("Nueva nota: "))
            estudiantes[1][2] = nota
            print(estudiantes[1])

        if nume == "Diego Argueta":
            nota = int(input("Nueva nota: "))
            estudiantes[2][2] = nota
            print(estudiantes[2])
        
        if nume == "José Calzá":
            nota = int(input("Nueva nota: "))
            estudiantes[3][2] = nota
            print(estudiantes[3])
        
        if nume == "Johan Colorado":
            nota = int(input("Nueva nota: "))
            estudiantes[4][2] = nota
            print(estudiantes[4])
        
        if nume == "Anna Custodio":
            nota = int(input("Nueva nota: "))
            estudiantes[5][2] = nota
            print(estudiantes[5])

        if nume == "Javier Escobar":
            nota = int(input("Nueva nota: "))
            estudiantes[6][2] = nota
            print(estudiantes[6])
        
        if nume == "Jordy Figueroa":
            nota = int(input("Nueva nota: "))
            estudiantes[7][2] = nota
            print(estudiantes[7])
        
        if nume == "Ángel Galdámez":
            nota = int(input("Nueva nota: "))
            estudiantes[8][2] = nota
            print(estudiantes[8])
        
        if nume == "Joshua García":
            nota = int(input("Nueva nota: "))
            estudiantes[9][2] = nota
            print(estudiantes[9])




        


print("\n")
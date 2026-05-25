''' 	UNIVERSIDAD DEL VALLE DE GUATEMALA
    ANGEL FERNANDO GALDAMEZ GONZALEZ - CARNE 26135
    SECCION 120 - ALGORITMOS Y PROGRAMACION BASICA
    GUATEMALA, 11 DE MAYO DE 2026
                EJERCICIO 8		'''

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
    print(2*"====================================")
    print("SISTEMA DE REGISTRO ACADÉMICO")
    print("1. Buscar estudiante por carnet")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")
    print(2*"=====================================")
    
    opcion = int(input("Por favor ingrese una opción\n"))
    
    if opcion == 1:
        carne_buscar = int(input("Ingrese el numero de carnet del estudiante"))
        encontrado = False
        
        for i in estudiantes:
            if i[0] == carne_buscar:
                print("\nEstudiante encontrado!")
                print(f"Carné: {i[0]}, Nombre: {i[1]}, Nota:{i[2]}, Carrera: {i[3]}")
                encontrado = True
                break
            else:
                encontrado = False
                
        if encontrado == False:
            print("\nEl estudiante no está inscrito en este curso")

    elif opcion == 2:
        print("\nPor favor ingrese los siguientes datos: ")
        carnet = int(input("Ingrese el número de carnet\n"))
        nombre = input("Ingrese el nombre y apellido del estudiante\n")
        nota = int(input("Ingrese la nota final del estudiante\n"))
        carrera = input("Ingrese la carrera del estudiante\n")
        nuevo_estudiante: [carnet, nombre, nota, carrera]
        estudiantes.append(nuevo_estudiante)
        print("Estudiante agregado: ", estudiantes[-1])

    elif opcion == 3:
        carnet_remov = int(input("Ingrese el número de carnet del estudiante a remover"))
        presente = False
        
        for e in estudiantes:
            if e[0] == carnet_remov:
                presente = True
                estudiantes.remove(e)
                
                print("Estudiante eliminado:", e[1])
                break
            else:
                presente = False
        if presente == False:
            print("El estudiante no está en la lista")
        
    elif opcion == 4:
        print("\nA continuación se presentarán los estudiantes agregados:\n")
        for a in estudiantes:
            print(f"Carné: {a[0]}, Nombre: {a[1]}, Nota:{a[2]}, Carrera: {a[3]}")
            
    elif opcion == 5:
        nombre_buscar = input("Ingrese el nombre y primer apellido del estudiante a buscar:\n")
        encontrado = False
        
        for n in estudiantes:
            if n[1] == nombre_buscar:
                encontrado = True
                print("Estudiante encontrado!")
                print(f"Carné: {n[0]}, Nombre: {n[1]}, Nota:{n[2]}, Carrera: {n[3]}")
            else:
                encontrado = False
        if encontrado == False:
            print("El estudiante no está en la base de datos")
        
    elif opcion == 6:
        num_carnet = int(input("Ingrese el número de carnet del estudiante a cambiar nota\n"))
        encontrado = False
        
        for i in estudiantes:
            if num_carnet == i[0]:
                encontrado = True
                print(f"El estudiante seleccionado es:\nCarné: {i[0]}, Nombre: {i[1]}, Nota: {i[2]}, Carrera: {i[3]}")
                nota_new = int(input("Ingrese la nueva nota del estudiante"))
                i[2] = nota_new
                print(f"Datos actualizados:\nCarné: {i[0]}, Nombre: {i[1]}, Nota:{i[2]}, Carrera: {i[3]}")
            else:
                encontrado = False

        if encontrado == False:
                print("El estudiante no se encuentra en la base de datos")
                
    elif opcion == 7:
        print("A continuación se mostrará el promedio del curso:")
        promediada = 0
        contador = 0
        print("Los valores individuales son: ")
        for a in estudiantes:
            promediada += a[2]
            contador += 1
            print(f"{contador}. {a[2]}")
        
        promedio_curso = (promediada/contador)
        print(f"El promedio de la clase es: {promedio_curso}")
        
    elif opcion == 8:
        print("Saliendo del programa")
        
    

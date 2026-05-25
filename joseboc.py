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
while opcion !=8:
    print("\nSistema de registro Academico")
    print("1, buscar  estudiante por su carne")
    print("2, agregar nuevo estudiante")
    print("3, eliminar estudiante ")
    print("4, Mostrar todos los estudiante")
    print("5, Buscar estudiante por nombre")
    print("6, Modificar la nota de un estudiante")
    print("7, Mostrar promedio del curso")
    print("8, Salir del sistema")
    opcion = int(input("seleccina una opcion:"))
    
    if opcion == 1:
        carne_buscar = int(input("ingresar el # de carne del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print("Estudiante encontrado")
                print("Carne: ", est[0], "Nombre: ", est[1], "Nota:", est[2], "carrera:",est[3])
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no este inscrito en este curso")
    elif opcion == 2:
        ide = int(input("ingrese el numero de carne del nuevo estudiante: "))
        name = input("ingrese el nombre del nuevo estudiante: ")
        grade = float(input("ingrese la nota del nuevo estudiante:"))
        carrera = input("ingrese carrera del nuevo estudiante:")
        new_list = [ide,name,grade,carrera]
        estudiantes.append(new_list)
        print(estudiantes)
    elif opcion == 3:
        carne_eliminar = int(input("Ingresa el número de carné del estudiante a eliminar: "))
        encontrado = False
        for est in estudiantes:
            if est[0] == carne_eliminar:
                estudiantes.remove(est)
                print(f"\nEstudiante con carné {carne_eliminar} eliminado exitosamente.")
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no está inscrito en este curso.")
    elif opcion == 4:
        for est in estudiantes:
            print((est[0], est[1], est[2], est[3]))
    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante a buscar: ")
        encontrado = False
        for est in estudiantes:
            if est[1] == nombre_buscar:
                print("Estudiante encontrado")
                print("Carne: ", est[0], "Nombre: ", est[1], "Nota:", est[2], "Carrera:", est[3])
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no esta inscrito en este curso")
    elif opcion == 6:
        carne_mod = int(input("Ingresa el numero de carne del estudiante a modificar: "))
        encontrado = False
        for est in estudiantes:
            if est[0] == carne_mod:
                nueva_nota = float(input("Ingresa la nueva nota final: "))
                est[2] = nueva_nota
                print("Nota actualizada: ", est[1], "Nota:", est[2])
                encontrado = True
        if encontrado == False:
            print("\nEl estudiante no esta inscrito en este curso")
    elif opcion == 7:
        total = 0
        for est in estudiantes:
            total += est[2]
        promedio = total / len(estudiantes)
        print("Promedio general del curso: ", promedio)
    elif opcion == 8:
        print ("saliendo del programa")
    else:
        print("\nOpción no válida. selecciona una opción del 1 al 8.")
estudiantes = [
    [25137, "Michelle Aguirre", 91, "Marketing y Business"],
    [26579, "Valeria Argueta", 87, "Química"],
    [26038, "Diego Argueta", 95, "Química"],
    [26103, "José Calzia", 89, "Mecatrónica"],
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
    print("============================================")
    print("1. Buscar estudiante por su carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")
    print("============================================")
    opcion = int(input("Seleccione una opción: "))
    print("============================================")
    if opcion == 1:
        print("A continuación se buscará al estudiante mediante su carné")
        carenc = int(input("Carné: "))
        print("============================================")
        encontrado = False
        for car in estudiantes:
            if car[0] == carenc:
                encontrado = True
                print("Estudiante encontrado")
                print("Carne: ", car[0], "Nombre: ", car[1], "Nota: ", car[2], "Carrera", car[3])
        if encontrado == False:
            print("Estudiante no encontrado")
        print("============================================")
    elif opcion == 2:
        print("A continuación se le permitirá agregar un estudiante")
        print("============================================")
        dat1 = int(input("Carné nuevo: "))
        dat2 = str(input("Nombre nuevo: "))
        dat3 = int(input("Nota nueva: "))
        dat4 = str(input("Carrera nueva: "))
        print("============================================")
        elemnuev = [dat1,dat2,dat3,dat4]
        estudiantes.append(elemnuev)
        print("============================================")
    elif opcion == 3:
        print("A continuación se le permitirá eliminar un estudiante")
        print("============================================")
        elim = int(input("Carné del estudiante que desea eliminar: "))
        print("============================================")
        esteliminado = False
        for eliminador in estudiantes:
            if eliminador[0] == elim:
                estudiantes.remove(eliminador)
                print("Estudiante encontrado y eliminado")
                esteliminado = True
        if esteliminado == False:
            print("No se eliminó ningún estudiante, asegure insertar el carné correctamente")
        print("============================================")
    elif opcion == 4:
        print("A continuación se muestran todos los estudiantes")
        print("============================================")
        for n in estudiantes:
            print(n)
    elif opcion == 5:
        print("A continuación se buscará al estudiante mediante su Nombre y Apellido")
        nomb = str(input("Nombre: "))
        print("============================================")
        encontrado = False
        for nom in estudiantes:
            if nom[1] == nomb:
                encontrado = True
                print("Estudiante encontrado")
                print("Carne: ", nom[0], "Nombre: ", nom[1], "Nota: ", nom[2], "Carrera", nom[3])
        if encontrado == False:
            print("Estudiante no encontrado")
        print("============================================")
    elif opcion == 6:
        print("A continuación se le permitirá cambiar la nota final de un estudiante. Ingrese el carné del estudiante para seleccionarlo")
        altnot = int(input("Carné: "))
        print("============================================")
        encontrado = False
        for nota in estudiantes:
            if nota[0] == altnot:
                encontrado = True
                print("Estudiante encontrado. Datos actuales: ")
                print("Carne: ", nota[0], "Nombre: ", nota[1], "Nota: ", nota[2], "Carrera", nota[3])
                nota[2] = int(input("Nueva nota: "))
                print("============================================")
                print("Nuevos datos")
                print("Carne: ", nota[0], "Nombre: ", nota[1], "Nota: ", nota[2], "Carrera", nota[3])
        if encontrado == False:
            print("Estudiante no encontrado")
        print("============================================")
    elif opcion == 7:
        print("A continuación se muestra el promedio del curso")
        print("============================================")
        tot = 0
        div = 0
        print("Notas: ")
        for p in estudiantes:
            print(p[2])
            tot += p[2]
            div += 1
        print("Cálculo: ", tot, "/", div)
        prom = tot/div
        print("============================================")
        print("El promedio es: ", prom)
    elif opcion == 8:
        print("============================================")
        print("Fin del programa")
        print("============================================")
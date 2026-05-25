def buscar(carne):
    encontrado = False
    posicion = 0

    for i in range(len(estudiantes)):
        if carne == estudiantes[i][0]:
            encontrado = True
            posicion = i
    
    if encontrado:
        print("Estudiante encontrado en la posicion", posicion)
        print(estudiantes[posicion])
    else:
        print("Estudiante no encontrado")

def agregar(carnet, nombre, nota, carrera, estudiantes):

    estudiantes.append([carnet,nombre,nota,carrera,])
    print("Estudiante agregado con exito")

def eliminar(carne):

    encontrado = False
    posicion = 0

    for i in range(len(estudiantes)):
        if carne == estudiantes[i][0]:
            encontrado = True
            posicion = i
    
    if encontrado:
        estudiantes.pop(posicion)
        print("Estudiante eliminado con exito")
    else:
        print("Estudiante no encontrado")

def buscarNombre(nombre):

    encontrado = False
    posicion = 0

    for i in range(len(estudiantes)):
        if nombre == estudiantes[i][1]:
            encontrado = True
            posicion = i
    
    if encontrado:
        print("Estudiante encontrado en la posicion", posicion)
        print(estudiantes[posicion])
    else:
        print("Estudiante no encontrado")

def modificarNota(carne, nota):

    encontrado = False
    posicion = 0

    for i in range(len(estudiantes)):
        if carne == estudiantes[i][0]:
            encontrado = True
            posicion = i
    
    if encontrado:
        estudiantes[posicion][2] = nota
        print("Nota modificada con exito")
    else:
        print("No se encontro el estudiante")

def promedio():

    suma = 0

    for i in range(len(estudiantes)):

        suma += estudiantes[i][2]
    
    return suma/len(estudiantes)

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
    print("\n Sistema de registro academico")
    print("1. Buscar estudiantes por carnet")
    print("2. Agregar un nuevo estudiante")
    print("3. Eliminar un estudiantes")
    print("4. Mostras todos los estudiantes")
    print("5. Buscar estudiantes por nombre")
    print("6. Modificar nota de los estudiantes")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")

    opcion = int(input("Ingresa el valor de la funcion que deseas realizar: "))

    if opcion == 1:
        estudiante = int(input("Ingresa el carnet del estudiante que deseas buscar: "))
        buscar(estudiante)
    
    elif opcion == 2:

        carnet = int(input("Ingresa el carnet del estudiante que deseas agregar: "))
        nombre = input("Ingresa el nombre del estudiantes: ")
        nota = input("Ingresa la nota del curso del estudiante: ")
        carrera = input("Ingresa la carrera del estudiante: ")

        agregar(carnet, nombre, nota, carrera, estudiantes)
    
    elif opcion == 3:

        carnetEstudiante = int(input("Ingresa el carnet del estudiantes que deseas eliminar: "))
        eliminar(carnetEstudiante)

    elif opcion == 4:

        print("Carnet\tNombre\tNota\tCarrera")
        for i in range(len(estudiantes)):

            print(estudiantes[i])
    
    elif opcion == 5:
        nombreBusqueda = input("Ingresa el nombre del estudiantes: ")
        buscarNombre(nombreBusqueda)
    
    elif opcion == 6:
        estudianteModificar = int(input("Ingresa el carnet del estudiante del cual deseas modificar su nota: "))
        notaModificada = int(input("Ingresa la nueva nota para el estudiante: "))
        modificarNota(estudianteModificar, notaModificada)
    
    elif opcion == 7:

        promedioNotas = promedio()
        print("El promedio de notas es de:", promedioNotas)
    elif opcion == 8:
        print("Saliendo del programa.")

        
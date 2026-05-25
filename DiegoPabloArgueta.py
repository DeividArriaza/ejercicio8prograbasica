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

print("\nSISTEMA DE REGISTRO ACADÉMICO")
print("1. Buscar estudiante por su carné")
print("2. Agregar nuevo estudiante")
print("3. Eliminar a un estudiante")
print("4. Mostrar todos los estudiantes")
print("5. Buscar estudiante por nombre")
print("6. Modificar nota de un estudiante")
print("7. Mostrar promedio del curso")
print("8. Salir del programa")

opcion = int(input("Selecciona una opción: "))

# 1. Buscar por carné
if opcion == 1:
    carne_buscar = int(input("Ingresa el # de carné: "))
    encontrado = False

    for est in estudiantes:
        if est[0] == carne_buscar:
            print("Estudiante encontrado!")
            print(est)
            encontrado = True
            break

    if not encontrado:
        print("El estudiante no está inscrito.")

# 2. Agregar estudiante
elif opcion == 2:
    ide = int(input("Introduce el número de Carné: "))
    name = input("Introduce el Nombre: ")
    grade = float(input("Introduce la Nota: "))
    carrera = input("Introduce la Carrera: ")

    new_list = [ide, name, grade, carrera]
    estudiantes.append(new_list) 

    print("Estudiante agregado.")
    print(estudiantes)

# 3. Eliminar estudiante
elif opcion == 3:
    carne_eliminar = int(input("Carné a eliminar: "))
    encontrado = False

    for est in estudiantes:
        if est[0] == carne_eliminar:
            estudiantes.remove(est)
            print("Estudiante eliminado.")
            print(estudiantes)
            encontrado = True
            break

    if not encontrado:
        print("No se encontró el estudiante.")

# 4. Mostrar todos
elif opcion == 4:
    for est in estudiantes:
        print(est)

# 5. Buscar por nombre
elif opcion == 5:
    nombre = input("Nombre a buscar: ").lower()
    encontrado = False

    for est in estudiantes:
        if nombre in est[1].lower():
            print(est)
            encontrado = True

    if not encontrado:
        print("No se encontró el estudiante.")

# 6. Modificar nota
elif opcion == 6:
    carne = int(input("Carné del estudiante: "))
    encontrado = False

    for est in estudiantes:
        if est[0] == carne:
            nueva_nota = float(input("Nueva nota: "))
            est[2] = nueva_nota
            print("Nota actualizada.")
            print(estudiantes)
            encontrado = True
            break

    if not encontrado:
        print("No se encontró el estudiante.")

# 7. Promedio del curso
elif opcion == 7:
    suma = 0

    for est in estudiantes:
        suma += est[2]

    promedio = suma / len(estudiantes)
    print("Promedio del curso:", promedio)

# 8. Salir
elif opcion == 8:
    print("Saliendo del programa...")
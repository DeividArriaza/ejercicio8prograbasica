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


print("\nSistema de registro académico")
print("1. Buscar estudiantes por carné")
print("2. Agregar nuevo estudiante")
print("3. Eliminar a un estudiante")
print("4. Mostrar todos los estudiantes")
print("5. Buscar estudiante por nombre")
print("6. Modificar la nota de un estudiante")
print("7. Mostrar promedio del curso")
print("8. Salir del sistema")

opcion=int(input("Selecciona una opción: "))

if opcion ==1:
    carne_buscar=int(input("ingresa el # de carné del estudiante a buscar: "))
    encontrado = False
    
    for est in estudiantes:
        if est[0] == carne_buscar:
            print("Estudiante encontrado!")
            print("Carné: ", est[0], "Nombre: ", est[1], "Nota: ", est[2], "carrera: ", est[3])
            encontrado = True
            
    if encontrado == False:
        print("\nEl estudiante no está inscrito en este curso")
elif opcion == 2:
    ide = int(input("ingrese el número de carné del nuevo estudiante"))
    name = input("Ingrese el nombre del nuevo estudiante")
    grade = float(input("ingresa la nota del nuevo estudiante"))
    carrera = input("ingresa la carrera del nuevo estudiante")
    new_list = [ide, name, grade, carrera]
    estudiantes.append(new_list)
    print(estudiantes)
    
elif opcion == 3:
    eliminar = int(input("Ingrese el número de carné del estudiante: "))
    encontrado = False

    for est in estudiantes:
        if est[0] == eliminar:
            estudiantes.remove(est)
            print("Estudiante eliminado correctamente.")
            encontrado = True

    if encontrado == False:
        print("El estudiante no está inscrito en este curso")

    print("Listado actual:", estudiantes)


elif opcion == 4:
    print("Listado de estudiantes")
    for est in estudiantes:
        print("Carné: ", est[0], "Nombre: ", est[1], "Nota: ", est[2], "carrera: ", est[3])
    

elif opcion == 5:
    name_buscar=input("ingresa el nombre del estudiante a buscar: ")
    encontrado = False
    
    for est in estudiantes:
        if est[1] == name_buscar:
            print("Estudiante encontrado!")
            print("carne: ", est[0], "Nombre: ", est[1], "Nota: ", est[2], "carrera: ", est[3])
            encontrado = True
            
elif opcion == 6:
    carne = int(input("Ingrese el número de carné del estudiante: "))
    encontrado = False

    for est in estudiantes:
        if est[0] == carne:
            nueva_nota = float(input("Ingrese la nueva nota: "))
            est[2] = nueva_nota
            print("Nota actualizada correctamente.")
            encontrado = True

    if encontrado == False:
        print("El estudiante no está inscrito en este curso")
        
elif opcion == 7:
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
    else:
        suma = 0
        for est in estudiantes:
            suma += est[2]

        promedio = suma / len(estudiantes)
        print("El promedio del curso es:", promedio)
elif opcion == 8:
        activo = False
        print("Saliendo")

else:
        print("Opción inválida")
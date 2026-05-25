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
    print("Sistema de Gestión de Estudiantes")
    print("1. Buscar estudiante por número de carné")
    print("2. Agregar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")
    
    opcion = int(input("Selecciona una opcion: ")) 
    
    if opcion == 1:
        carne_buscar = int(input("Ingresa el carne a buscar: "))
        encontrado = False
        for est in estudiantes:
            if est[0] == carne_buscar:
                print(f"Estudiante encontrado: Carne: {est[0]}, Nombre: {est[1]}, Nota: {est[2]}, Carrera: {est[3]}")
                encontrado = True
                break
        if not encontrado:
            print("El estudiante no se encuentra registrado.")
            
    elif opcion == 2:
        ide = int(input("Ingresa el numero de carne: "))
        name = input("Ingresa el nombre completo: ")
        grade = float(input("Ingresa la nota final: "))
        carrera = input("Ingresa la carrera: ")
        new_list = [ide, name, grade, carrera]
        estudiantes.append(new_list)
        print("Estudiante agregado exitosamente.")
        
    elif opcion == 3:
        carne_eliminar = int(input("Ingresa el carne del estudiante a eliminar: "))
        eliminado = False
        for i in range(len(estudiantes)):
            if estudiantes[i][0] == carne_eliminar:
                estudiantes.pop(i)
                print("Estudiante eliminado correctamente.")
                eliminado = True
                break
        if not eliminado:
            print("No se encontro un estudiante")

    elif opcion == 4:
        print("\n--- Listado de Estudiantes ---")
        for est in estudiantes:
             print(f"Carné: {est[0]}, Nombre: {est[1]}, Nota: {est[2]}, Carrera: {est[3]}")
        
    elif opcion == 5:
        nombre_buscar = input("Ingresa el nombre del estudiante: ")
        encontrado = False
        for est in estudiantes:
            if nombre_buscar.lower() in est[1].lower():
                print(f"Estudiante encontrado: Carne: {est[0]}, Nombre: {est[1]}, Nota: {est[2]}, Carrera: {est[3]}")
                encontrado = True
        if not encontrado:
            print("No se encontro ningun estudiante.")



    elif opcion == 8:
        print("Estamos saliendo")
        
        
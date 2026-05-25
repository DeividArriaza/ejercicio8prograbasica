# Base de datos (lista de listas)
estudiantes = [
    [26579, "Valeria Argueta", 87, "Química"],
    [26038, "Diego Arge", 95, "Química"],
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
    print("\n=== SISTEMA DE REGISTRO ACADÉMICO ===")
    print("1. Buscar estudiante por carné")
    print("2. Agregar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir")

    opcion = int(input("Selecciona una opción: "))

    # 1 BUSCAR POR CARNe
    if opcion == 1:
        carnet = int(input("Ingrese el carné: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carnet:
                print(f"\nCarné: {est[0]}")
                print(f"Nombre: {est[1]}")
                print(f"Nota: {est[2]}")
                print(f"Carrera: {est[3]}")
                encontrado = True
                break

        if not encontrado:
            print("Estudiante no encontrado.")

    #2 AGREGAR
    elif opcion == 2:
        carnet = int(input("Ingrese carné: "))

        # Validar duplicado
        existe = any(est[0] == carnet for est in estudiantes)
        if existe:
            print("Ese carné ya existe.")
        else:
            nombre = input("Ingrese nombre: ")
            nota = float(input("Ingrese nota: "))
            carrera = input("Ingrese carrera: ")

            estudiantes.append([carnet, nombre, nota, carrera])
            print("Estudiante agregado.")

    #3 Borrar
    elif opcion == 3:
        carnet = int(input("Ingrese carné a eliminar: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carnet:
                estudiantes.remove(est)
                print("Estudiante eliminado.")
                encontrado = True
                break

        if not encontrado:
            print("Estudiante no encontrado.")

    # 4 MOSTRAR TODOS
    elif opcion == 4:
        if not estudiantes:
            print("No hay estudiantes.")
        else:
            for est in estudiantes:
                print(f"Carné: {est[0]}, Nombre: {est[1]}, Nota: {est[2]}, Carrera: {est[3]}")

    # 5 BUSCAR POR NOMBRE
    elif opcion == 5:
        nombre = input("Ingrese el nombre: ").lower()
        encontrados = False

        for est in estudiantes:
            if nombre in est[1].lower():
                print(f"Carné: {est[0]}, Nombre: {est[1]}, Nota: {est[2]}, Carrera: {est[3]}")
                encontrados = True

        if not encontrados:
            print("No se encontraron estudiantes con ese nombre.")

    # 6 MODIFICAR NOTA
    elif opcion == 6:
        carnet = int(input("Ingrese el carné: "))
        encontrado = False

        for est in estudiantes:
            if est[0] == carnet:
                nueva_nota = float(input("Ingrese nueva nota: "))
                est[2] = nueva_nota
                print("Nota actualizada.")
                encontrado = True
                break

        if not encontrado:
            print("Estudiante no encontrado.")

    # 7 PROMEDIO
    elif opcion == 7:
        if len(estudiantes) == 0:
            print("No hay datos.")
        else:
            suma = 0
            for est in estudiantes:
                suma += est[2]

            promedio = suma / len(estudiantes)
            print(f"Promedio del curso: {promedio:.2f}")

    # 8 SALIR
    elif opcion == 8:
        print("Saliendo del sistema...")

    else:
        print("Opción inválida.")
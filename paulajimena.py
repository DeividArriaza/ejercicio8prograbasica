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
while opcion != 5:
    print("Registro académico\n")
    print("1. Buscar estudiante por su carnet")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. Buscar estudiante por nombre")
    print("6. Modificar la nota de un estudiante")
    print("7. Mostrar promedio del curso")
    print("8. Salir del sistema")
    opcion=int(input("Selecciona una opción:"))
    if opcion==1:
        buscar_canet = int(input("Ingrese el número de carne del estudiante: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == buscar_canet:
                print("\nEl estudiante si esta en la base de datos")
                print ("\n", est,"\n")
                encontrado=True
        if encontrado==False:
                print("\nEstudiante no encontrado\n")
    elif opcion==2:
        ID=int(input("Ingrese el número de carnet del nuevo estudiante: "))
        nombre=input("Ingrese el nombre del nuevo estudiante: ")
        nota=float(input("Ingrese la nota del nuevo estudiante: "))
        carrera=input("Ingrese la carrera de carnet del nuevo estudiante: ")
        nuevo_est=[ID,nombre,nota,carrera]
        estudiantes.append(nuevo_est)
    elif opcion==3:
         est_carnet=int(input("Ingrese el número de carnet del nuevo estudiante: "))
         for i in estudiantes:
             if est_carnet == i[0]:
                 estudiantes.remove(i)
    elif opcion==4:
       print("Listado de estudiantes")
       for est in estudiantes:
           print(est)
    elif opcion==5:
        buscar_nombre = input("Ingrese el nombre y apellido del estudiante: ")
        encontrado = False
        
        for est in estudiantes:
            if est[1] == buscar_nombre:
                print("\nEl estudiante si esta en la base de datos")
                print ("\n", est,"\n")
                encontrado=True
        if encontrado==False:
                print("\nEstudiante no encontrado\n")
    elif opcion==6:
        buscar_nombre = input("Ingrese el nombre y apellido del estudiante: ")
        
        for est in estudiantes:
            if est[1] == buscar_nombre:
                print (est[2])
                print("Se cambiara la nota")
                est[2]=input("Escribe la nueva nota del estudiante: ")
                print(est)
        
    elif opcion == 7:
        total=0
        suma=0
        for n in estudiantes:
            print("Notas",n[2])
            total= total + n[2]
            suma =suma + 1
        promedio=total/suma
        print ("Promedio: ", promedio)
       
    elif opcion==8:
        print("Saliendo de programa")
    else:
        print("Opción no registrada en el menú")
        
        
                
            
        
    
               

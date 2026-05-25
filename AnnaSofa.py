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
    print ("\nSISTEMA DE REGISTRO ACADÉMICO")
    print ("1. Buscar estudiante por su carné")
    print ("2. Agregar nuevo estudiante")
    print ("3. Eliminar a un estudiante")
    print ("4. Mostrar todos los estudiantes")
    print ("5. Buscar estudiante por nombre")
    print ("6. Modificar la nota del estudiante")
    print ("7. Mostrar promedio del curso")
    print ("8. Salir del sistema")
    
    opcion = int(input("Selecciona una opción "))
    
    if opcion == 1:
        carne_buscar = int(input("Ingresa el # de carné del estudiante a buscar: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print ("\nEstudiante encontrado")
                print ("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est [2], "CARRERA: ", est[3])
                encontrado = True
                
        if encontrado == False:
            print ("\nEl estudiante no está inscrito en este curso")
            
    elif opcion == 2:
        ide = int(input("Ingresa el número de carné del nuevo estudiante: "))
        name = input("Ingresa el nombre del nuevo estudiante: ")
        grade = float(input("Ingresa la nota del nuevo estudiante: "))
        carrera = input ("Ingresa la carrera del nuevo estudiante: ")
        new_list = [ide, name, grade, carrera]
        
        estudiantes.append(new_list)
        
    elif opcion == 3:
        carne_eli = int(input("Ingresa el # de carné del estudiante a eliminar: "))
        
        for est2 in estudiantes:
            if est2[0] == carne_eli:
                estudiantes.remove(est2)
                
                print ("\nEstudiante eliminado")
                
        
    elif opcion == 4:
        print ("\LISTADO DE ESTUDIANTES")
        for est in estudiantes:
            print ("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est [2], "CARRERA: ", est[3])
            
    elif opcion == 5:
       nom_buscar = (input("Ingresa el nombre del estudiante a buscar: "))
       encontrado = False
       
       for est in estudiantes:
            if est[1] == nom_buscar:
                print ("\nEstudiante encontrado")
                print ("CARNÉ: ", est[0], "NOMBRE: ", est[1], "NOTA: ", est [2], "CARRERA: ", est[3])
                encontrado = True
       
       if encontrado == False:
            print ("\nEl estudiante no está inscrito en este curso")
            
 
    elif opcion == 6:
        carne_buscar = int(input("Ingresa el # de carné del estudiante para modificar su nota: "))
        encontrado = False
        
        for est in estudiantes:
            if est[0] == carne_buscar:
                print ("\nEstudiante encontrado")
                nueva_nota = (int(input("Ingrese la nueva nota del estudiante: ")))
                est[2] = nueva_nota
                print ("Nota modificada correctamente")
                encontrado = True
                
    elif opcion == 7:
        suma = 0
        
        for est in estudiantes:
            suma = suma + est[2]
            
        promedio = suma/len(estudiantes)
        
        print ("El promedio del curso es de:",promedio)
                          
        
    elif opcion == 8:
        print ("\nSaliendo del programa")
        
        


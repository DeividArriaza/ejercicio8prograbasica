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

opcion= 0
while opcion !=8:
    print("Sistema de registro academico")
    print("1. buscar estudiante por su carné")
    print("2. Agregar nuevo estudiante")
    print("3. Eliminar a un estudiante")
    print("4. Mostrar todos los estudiantes")
    print("5. buscar estudiante por nombre")
    print("6. modificar la nota de un estudiante")
    print ("7.mostrar promedio del curso")
    print("8. salir del programa")
    
    opcion =int(input("Selecciona una opción:"))
    if opcion==1 :
        carne_buscar= int(input("ingrese el número de carné del estudiante a buscar:"))
        encontrado= False
            
        for est in estudiantes:
            if est[0] ==carne_buscar:
                print("estudiante encontrado")
                print("Carné",est[0], "nombre", est[1], "Nota", est[2], "carrera", est[3])
                encontrado=True
                
        if encontrado== False:
            print("El estudiante no esta inscrito en este curso")
    elif opcion==2:
        ide=int(input("ingresa el número de carné del nuevo estudiante"))
        name= input("ingresa el nomnbre del nuevo estudiante")
        grade=float(input("ingresa la nota del nuevo estudiante"))
        carrera= input("ingresa la carrera del nuevo estudiante")
        new_list=[ide, name,grade,carrera]
        estudiantes.append(new_list)
        print(estudiantes)
        
    elif opcion ==3:
       carne_eli= int(input("ingrese el carné del estudiante que desea eliminar"))
       for est2 in estudiantes:
            if est2[0] == carne_eli:
                estudiantes.remove(est2)
                print("estudiante eliminado")
                print(estudiantes)
                
        
        
    elif opcion==4:
        print("Listado de estudiantes")
        for est in estudiantes:
            print("Carné",est[0], "nombre", est[1], "Nota", est[2], "carrera", est[3])
            
    elif opcion==5:
        nombre_buscar=input("ingrese el nombre del estudiante a buscar:")
        encontrado= False
            
        for est3 in estudiantes:
            if est3[1] ==nombre_buscar:
                print("estudiante encontrado")
                print("Carné",est3[0], "nombre", est3[1], "Nota", est3[2], "carrera", est3[3])
                encontrado=True
        if encontrado== False:
            print("El estudiante no esta inscrito en este curso")
            
    elif opcion ==6:
        carne_mod= int(input("ingrese el carné del estudiante:"))
        encontrado= False
        
        for est4 in estudiantes:
            if est4[0] == carne_mod:
                print("estudiante encontrado")
                print("Nota actual:", est4[2])
                nueva_nota= float(input("ingrese la nueva nota:"))
                est4[2] = nueva_nota
                print("nota modificada correctamente")
                print("Carné",est4[0], "nombre", est4[1], "Nota", est4[2], "carrera", est4[3])
                encontrado= True
        if encontrado == False:
            print("El estudiante no esta inscrito en este curso")
            
    elif opcion ==7:
        suma= 0
        
        for est5 in estudiantes:
            suma = suma + est5[2]
        promedio = suma / len(estudiantes)
        print("El promedio general del curso es:", promedio)
        
    elif opcion ==8:
        print("saliendo del programa")
            
                
                
#1. Base de datos: Columna 1: Carné; Columna 2: Nombre; Columna 3: Promedio; Columna 4: Carrera.
estudiantes = [
    [25137, "Michelle Aguirre", 91, "Marketing y Business"],
    [26579, "Valeria Argueta", 87, "Química"],
    [26038, "Diego Argueta", 95, "Química"],
    [26103, "José Calzá", 89, "Mecatrónica"],
    [26178, "Johan Colorado", 93, "Química"],
    [26197, "Anna Custodio", 84, "Marketing y Business"],
    [26180, "Javier Escobar", 96, "Mecatrónica"],
    [26372, "Jhordy Figueroa", 88, "Química"],
    [26135, "Ángel Galdámez", 90, "Química"],
    [26171, "Joshua García", 92, "Mecatrónica"]
]

#2. Definir funciones.
#2.1. Función para añadir un estudiante.
def addEstudiante(a, b, c, d): #a: Carné, b: Nombre, c: Promedio, d: Carrera
    estudiantes.append([a, b, c, d])

#2.2. Función para eliminar un estudiante.
def deleteEstudiante(ed): #ed: Estudiante a eliminar.
    estudiantes.pop(ed)

#3.3. Función para localizar la fila donde se encuentra un dato (usado en cambiar nota de un estudiante).
def posicionNota(nc): #nc: Número de Carné
    i = 0
    posicion = -1
    while i < len(estudiantes) and posicion == -1:
        if estudiantes[i][0] == nc:
            posicion = i
        i += 1
    return posicion

#3.4. Función para el promedio general
def promedioGeneral():
    sum = 0
    for std in estudiantes:
        sum += std[2]
    return sum / len(estudiantes)


#4. Variables a usar en varios puntos del programa.
import time
menu = """1. Buscar estudiante por su carné
2. Agregar a un estudiante
3. Eliminar estudiante
4. Mostrar todos los estudiantes
5. Buscar estudiante por nombre
6. Modificar nota de estudiante
7. Mostrar promedio del curso
8. Salir del programa"""
separador = "-----------------------------------------------------------------------------------"

#5. Programa final.
#5.1. Bienvenida
print(f"{separador}\nBienvenido al Sistema de Registro Académico.\nPor favor seleecione una de las siguientes opciones:")

#5.2. Uso de ciclo while para que el usuario utilice indefinidamente el programa hasta que lo desee.
opcion = 0
while opcion != 8:

#5.3. Permite brindar de nuevo las opciones si el usuario teclea un caracter en lugar de un dígito.
    try:
        opcion = int(input(f"{menu}\n\tSu respuesta: "))
    except ValueError:
        print(f"{separador}\nLa opción ingresada no es una opción compatible. Intentelo de nuevo")
        time.sleep(1)
    print(separador)
    if opcion == 8:
        continue

#5.4. Opción 1: Buscar un estudiante por su carné.
    if opcion == 1:
        stdL = False #stdL: Estudiante localizado.
        cns = int(input("LOCALIZAR ESTUDIANTE\nPor favor, ingrese el número de carné: ")) #cns: Carné solicitado.
        print(separador)
        for std in estudiantes: #std: estudiante
            if cns == std[0]:
                print("Cargando datos...")
                time.sleep(2)
                print(f"Carné: {std[0]}\nNombre: {std[1]}\nCalificación: {std[2]}\nCarrera: {std[3]}")
                stdL = True
        if not stdL:
            print("Carné no localizado, inténte ingresar un número de carné válido.")
            print(separador)

#5.5. Agregar un nuevo estudiante.
    elif opcion == 2:
        r1 = False #r1: Respuesta 1.
        while r1 == False:
            nstd = input("Por favor, indica el nombre del estudiante: ") #nstd: Nuevo estudiante.
            cnstd = int(input("Por favor, indica el número de carné: ")) #cnstd: Carné nuevo estudiante.
            pnstd = int(input("Por favor, indica el promedio del estudiante: ")) #pnstd: Promedio nuevo estudiante.
            dnstd = input("Por favor, indica la carrera del estudiante: ") #dnstd: Carrera nuevo estudiante.
            r1 = input(f"""{separador}\n¡Atención!
Está a punto de añadir a un nuevo estudiante a la base de datos. Verifique que los datos sean correctos:
{nstd.capitalize()}, con carné no. {cnstd} y un promedio de {pnstd}, el cual cursa actualmente la carrera de {dnstd}
¿Los datos son correctos (Presione 1 si desea modificar los datos): """)
            if r1 == "1":
                r1 = False
                print(separador)
            else:
                print(f"{separador}\nValidando datos...")
                addEstudiante(cnstd, nstd.capitalize(), pnstd, dnstd)
                time.sleep(2)
                print("Estudiante añadido exitosamente")
                r1 = True

#5.6. Eliminar estudiante
    elif opcion == 3:
        r2 = False #r2: Respuesta 2.
        count1 = 0
        while r2 == False:
            print("Por favor,indique el número del estudiante que desea eliminar: ")
            time.sleep(2)
            for i, indx in enumerate(estudiantes):
                print(f"Estudiante {i}: {indx[1]}")
            delstd = int(input("\tTu respuesta: ")) #delstd: Eliminar estudiante.
            print(separador)
            r2 = input(f"""¡Atención!
Está a punto de eliminar a un estudiante de la base de datos. Verifique que los datos sean correctos:
{estudiantes[delstd][1]}, con carné no. {estudiantes[delstd][0]} y un promedio de {estudiantes[delstd][2]}, cursando actualmente la carrera de {estudiantes[delstd][3]}
¿Es correcto (Presione 1 si desea realizar algun cambio)?: """)
            print(separador)
            if r2 == "1":
                r2 = False
            else:
                print("Eliminando al estudiante...")
                deleteEstudiante(delstd)
                time.sleep(2)
                print("Estudiante eliminado exitosamente")
                r2 = True

#5.7. Mostrar todos los estudiantes.
    elif opcion == 4:
        print("Datos registrados:")
        time.sleep(2)
        print(separador)
        print(f"| {'Nombre':<25} | {'Carné':<10} | {'Carrera':<25} | {'Promedio':<10} |") #:<25 indica alinear un texto.
        print(separador)
        for std in estudiantes:
            carne, nombre, promedio, carrera = std
            print(f"| {nombre:<25} | {carne:<10} | {carrera:<25} | {promedio:<10} |")
        print(separador)

#5.8. Buscar estudiante por nombre.
    elif opcion == 5:
        stdL = False #stdL: Estudiante localizado.
        nameR = input("Por favor, ingrese el nombre del estudiante para obtener su información: ") #nameR: Solicitud de nombre.
        for std in estudiantes:
            if nameR in std[1]:
                carne, nombre, promedio, carrera = std
                print(f"Carné: {carne}\nNombre: {nombre}\nCalificación: {promedio}\nCarrera: {carrera}")
                stdL = True
        if not stdL:
            print("No se encontró el estudiante con ese nombre. Por favor, ingrese un nombre válido.")

#5.9. Modificar la nota de un estudiante.
    elif opcion == 6:
        r3 = False
        idR = int(input("Por favor, ingrese el número de carné: ")) #idR: Solicitud de carné
        posicion = posicionNota(idR)
        print(separador)
        while r3 == False:
            stdL = False #stdL: Estudiante localizado.
            for std in estudiantes:
                if idR == std[0]:
                    pChg = input(f"Ingrese la nueva nota para {estudiantes[posicion][1]}: ") #pChg: Cambiar nota.
                    r3 = input(f"""¡Atención!
Está a punto de modificar la nota de {estudiantes[posicion][1]}
Nota anterior: {estudiantes[posicion][2]}, Nota nueva: {idR}
¿Es correcto (Presione 1 si desea modificar el promedio del estudiante)?: """)
                    print(separador)
                    if r3 == "1":
                        r3 = False
                    else:
                        print("Modificando promedio...")
                        std[2] = pChg
                        time.sleep(2)
                        print("Promedio modificado exitosamente")
                        r3 = True
                        stdL = True
            if not stdL:
                print("Carné no localizado, inténte ingresar un número de carné válido.")
                time.sleep(1)
                r3 = True

#5.10. Mostrar el promedio del curso:
    elif opcion == 7:
        genP = promedioGeneral()
        print(f"El promedio general de los estudiantes es: {genP}")

#5.11. Valores fuera del intervalo
    else:
        print("La opción ingresada no es una opción compatible. Intentelo de nuevo")
        time.sleep(1)

#5.12.Volver al inicio.
    print(f"{separador}\nRegresando a inicio...")
    time.sleep(2)

#5.. Salir del programa.
print("Saliendo del programa...")
time.sleep(2)
print("Feliz día")
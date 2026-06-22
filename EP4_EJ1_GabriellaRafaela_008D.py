print("------ SISTEMA REGISTRO ESTUDIANTES ------")
colegio = []

def menu():
    print()
    print("------ MENÚ PRINCIPAL ------")
    print("1. Agregar Estudiante")
    print("2. Buscar Estudiante")
    print("3. Eliminar Estudiante")
    print("4. Actualizar Estados")
    print("5. Mostrar Estudiantes")
    print("6. Salir")
    print("----------------------------")

def opcion():
    op = input("Ingrese una opción: ")
    return op


def validar_enteros(enunciado):
    while True:
        try:
            n = int(input(enunciado))
            if n <= 0:
                print("Debe ingresar un número entero positivo.")
            else:
                return n
        except:
            print("Debe ingresar un número entero positivo.")

def validar_floats(enunciado):
    while True:
        try:
            n = float(input(enunciado))
            if n < 1 or 7 < n:
                print("Debe ingresar un número entre 1 y 7.")
            else:
                return n
        except:
            print("Debe ingresar un número entre 1 y 7.")

def validar_nombre(enunciado):
    while True:
        m = input(enunciado)
        espacios = 0
        for i in m:
            if i == " ":
                espacios += 1

        if len(m) == 0 or len(m) == espacios:
            print("El nombre no puede estar vacío ni ser solamente espacios en blanco.")
        else:
            return m
        


def agregar_estudiante():
    estudiante = {}
    nombre = validar_nombre("Ingrese el nombre del estudiante: ").lower()
    edad = validar_enteros("Ingrese la edad del estudiante: ")
    nota = validar_floats("Ingrese la nota del estudiante: ")

    estudiante["Nombre"] = nombre
    estudiante["Edad"] = edad
    estudiante["Nota"] = nota
    estudiante["Aprobado"] = False
    
    colegio.append(estudiante)
    print("¡Estudiante agregado exitosamente!")
    
def buscar_estudiante(nombre):
    n = False
    for i in colegio:
        if (i["Nombre"]).lower() == nombre:
            n = True
            return colegio.index(i)

def mostrar_estudiante(estudiante):
    print(f"Nombre: {estudiante['Nombre']}")
    print(f"Edad: {estudiante['Edad']}")
    print(f"Nota: {estudiante['Nota']}")
    if estudiante['Aprobado'] == True:
        print("Estado: Aprobado")
    else:
        print("Estado: Reprobado")

def eliminar_estudiante(nombre):
    index_estudiante = buscar_estudiante(nombre.lower())
    if index_estudiante is None:
        print(f"El estudiante {nombre} no se encuentra registrado.")
    else:
        colegio.pop(index_estudiante)
        print("¡Estudiante eliminado exitosamente!")

def actualizar_estado():
    for i in colegio:
        if i["Nota"] >= 4:
            i["Aprobado"] = True
        else:
            i["Aprobado"] = False
    return ("¡Estados actualizados exitosamente!")

def mostrar_todos():
    actualizar_estado()
    print("---- LISTA DE ESTUDIANTES ----")
    for i in colegio:
        mostrar_estudiante(i)
        print("******************************")
        print()
    


while True:
    menu()
    op = opcion()
    print()

    if op == "1":
        agregar_estudiante()

    elif op == "2":
        b_estudiante = input("Ingresar nombre del estudiante a buscar: ")
        index_estudiante = buscar_estudiante(b_estudiante.lower())

        if index_estudiante is None:
            print("Estudiante no encontrado.")
        else:
            print(f"Posición: {index_estudiante}")
            mostrar_estudiante(colegio[index_estudiante])

    elif op == "3":
        e_estudiante = input("Ingresar nombre del estudiante a eliminar: ")
        eliminar_estudiante(e_estudiante)

    elif op == "4":
        print(actualizar_estado())

    elif op == "5":
        mostrar_todos()

    elif op == "6":
        print("Gracias por usar el sistema. Vuelva Pronto")
        break

    else:
        print("Opción inválida.")


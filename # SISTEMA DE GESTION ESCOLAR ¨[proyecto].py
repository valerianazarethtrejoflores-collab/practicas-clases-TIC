# SISTEMA DE GESTION ESCOLAR EN PYTHON

alumnos = []

# MENU PRINCIPAL
while True:

    print("\n===== SISTEMA DE GESTION ESCOLAR =====")
    print("1. Agregar alumno")
    print("2. Consultar todos los alumnos")
    print("3. Buscar alumno")
    print("4. Modificar alumno")
    print("5. Eliminar alumno")
    print("6. Contar alumnos")
    print("7. Ordenar alumnos")
    print("8. Buscar por grupo")
    print("9. Reporte general")
    print("10. Salir")

    opcion = input("Selecciona una opcion: ")

    # 1. AGREGAR REGISTROS
    if opcion == "1":

        print("\nREGISTRAR ALUMNO")

        alumno = {
            "id": len(alumnos) + 1,
            "nombre": input("Ingresa el nombre: "),
            "edad": int(input("Ingresa la edad: ")),
            "grupo": input("Ingresa el grupo: "),
            "materia": input("Ingresa la materia: "),
            "calificacion": float(input("Ingresa la calificacion: "))
        }

        alumnos.append(alumno)

        print("Alumno registrado correctamente.")

    # 2. CONSULTAR REGISTROS
    elif opcion == "2":

        print("\nLISTA DE ALUMNOS")

        if len(alumnos) == 0:
            print("No hay alumnos registrados.")

        for alumno in alumnos:

            print("----------------------")
            for clave, valor in alumno.items():
                print(clave, ":", valor)

    # 3. BUSCAR REGISTROS
    elif opcion == "3":

        buscar = input("Ingresa el nombre o ID del alumno: ")
        encontrado = False

        for alumno in alumnos:

            if (alumno["nombre"].lower() == buscar.lower()
                or str(alumno["id"]) == buscar):

                print("\nALUMNO ENCONTRADO")

                for clave, valor in alumno.items():
                    print(clave, ":", valor)

                encontrado = True

        if encontrado == False:
            print("Alumno no encontrado.")

    # 4. MODIFICAR REGISTROS
    elif opcion == "4":

        id_buscar = input("Ingresa el ID del alumno que deseas modificar: ")
        encontrado = False

        for alumno in alumnos:

            if str(alumno["id"]) == id_buscar:

                print("Alumno encontrado.")

                alumno["nombre"] = input("Nuevo nombre: ")
                alumno["edad"] = int(input("Nueva edad: "))
                alumno["grupo"] = input("Nuevo grupo: ")
                alumno["materia"] = input("Nueva materia: ")
                alumno["calificacion"] = float(input("Nueva calificacion: "))

                print("Datos modificados correctamente.")

                encontrado = True

        if encontrado == False:
            print("Alumno no encontrado.")

    # 5. ELIMINAR REGISTROS
    elif opcion == "5":

        id_buscar = input("Ingresa el ID del alumno que deseas eliminar: ")
        encontrado = False

        for alumno in alumnos:

            if str(alumno["id"]) == id_buscar:

                alumnos.remove(alumno)

                print("Alumno eliminado correctamente.")

                encontrado = True
                break

        if encontrado == False:
            print("Alumno no encontrado.")

    # 6. CONTAR REGISTROS
    elif opcion == "6":

        print("Total de alumnos registrados:", len(alumnos))

    # 7. ORDENAR INFORMACION
    elif opcion == "7":

        alumnos.sort(key=lambda x: x["nombre"])

        print("\nALUMNOS ORDENADOS POR NOMBRE")

        for alumno in alumnos:
            print(alumno["nombre"], "-", alumno["grupo"])

    # 8. BUSQUEDA POR CRITERIO
    elif opcion == "8":

        grupo_buscar = input("Ingresa el grupo que deseas consultar: ")
        encontrado = False

        print("\nALUMNOS DEL GRUPO", grupo_buscar)

        for alumno in alumnos:

            if alumno["grupo"].lower() == grupo_buscar.lower():

                print(alumno["nombre"], "-", alumno["calificacion"])
                encontrado = True

        if encontrado == False:
            print("No hay alumnos en ese grupo.")

    # 9. REPORTE GENERAL
    elif opcion == "9":

        print("\n===== REPORTE GENERAL =====")

        total = len(alumnos)

        print("Total de alumnos:", total)

        if total > 0:

            suma = 0

            for alumno in alumnos:
                suma = suma + alumno["calificacion"]

            promedio = suma / total

            print("Promedio general:", round(promedio, 2))

            print("\nALUMNOS REGISTRADOS:")

            for alumno in alumnos:
                print(alumno["nombre"], "-", alumno["calificacion"])

        else:
            print("No hay informacion para mostrar.")

    # 10. SALIR DEL SISTEMA
    elif opcion == "10":

        print("Gracias por utilizar el sistema escolar.")
        break

    else:

        print("Opcion no valida. Intenta nuevamente.")
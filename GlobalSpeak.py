curso_1 = {"C001": ["Ingles Inicial", "Ingles", 4, True, "Online"]}
curso_2 = {"C002": ["Frances Basico", "Frances", 6, False, "Presencial"]}

vacantes_1 = {"C001": [149990, 20]}
vacantes_2 = {"C002": [189990, 10]}

lista_diccionario = [curso_1, curso_2]
lista_vacantes = [vacantes_1, vacantes_2]

def validacion_len (entrada):
    validacion = input(entrada).strip()
    if len(validacion) == 0:
        return 0
    else:
        validacion = validacion.lower().title()
        return validacion
    
def validacion_numero(entrada):
    try:
        numero = int(input(entrada))
        if numero <= 0:
            return False
        else:
            return numero
    except ValueError:
        return False

def buscar_idioma(lista_diccionario, lista_vacantes):
    idioma_busqueda = input("Ingresa el idioma de busqueda: ").lower().title().strip()
    for diccionario in lista_diccionario:
        clave = list(diccionario.keys())[0]
        if diccionario[clave][1] == idioma_busqueda:
            for vacante in lista_vacantes:
                clave_vacante = list(vacante.keys())[0]
                if clave_vacante == clave:
                    print(f"Curso: {diccionario[clave][0]}")
                    print(f"Idioma: {diccionario[clave][1]}")
                    print(f"Duracion: {diccionario[clave][2]} meses")
                    print(f"Certificación: { 'Curso certificado' if diccionario[clave][3] else 'No certificado' }")
                    print(f"Modalidad: {diccionario[clave][4]}")
                    print(f"Precio: ${vacante[clave][0]}")
                    print(f"Vacantes disponibles: {vacante[clave][1]}")
                    print("=========================================")
                    return
        
    print("No se encontró ningún curso con ese idioma. Intente nuevamente.")

def buscar_precio(lista_diccionario, lista_vacantes):
    try:
        precio_min = int(input("Ingresa el precio mínimo de búsqueda: "))
        precio_max = int(input("Ingresa el precio máximo de búsqueda: "))
    except ValueError:
        print("Por favor, ingresa un número válido para el precio.")
        return
    for vacante in lista_vacantes:
        clave_vacante = list(vacante.keys())[0]
        if vacante[clave_vacante][0] >= precio_min and vacante[clave_vacante][0] <= precio_max:
            for diccionario in lista_diccionario:
                clave_diccionario = list(diccionario.keys())[0]
                if clave_diccionario == clave_vacante:
                    print(f"Curso: {diccionario[clave_diccionario][0]}")
                    print(f"Idioma: {diccionario[clave_diccionario][1]}")
                    print(f"Duracion: {diccionario[clave_diccionario][2]} meses")
                    print(f"Certificación: { 'Curso certificado' if diccionario[clave_diccionario][3] else 'No certificado' }")
                    print(f"Modalidad: {diccionario[clave_diccionario][4]}")
                    print(f"Precio: ${vacante[clave_vacante][0]}")
                    print(f"Vacantes disponibles: {vacante[clave_vacante][1]}")
                    print("==================================")
        else:
            print("No se encontró ningún curso con ese rango de precios. Intente nuevamente.")
            return

def actualizar_precio(lista_vacantes):
    codigo = input("Ingresa el código del curso a actualizar: ").upper()
    for vacante in lista_vacantes:
        clave_vacante = list(vacante.keys())[0]
        if clave_vacante == codigo:
            print("Curso encontrado.")
            nuevo_precio = int(input("Ingrese el nuevo precio del curso: "))
            vacante[clave_vacante][0] = nuevo_precio
            print("Precio actualizado correctamente.")
            return
    else:
        print("No se encontró ningún curso con ese código. Intente nuevamente.")

def agregar_curso(lista_diccionario, lista_vacantes):
    codigo = input("Ingresa el codigo del curso: ").upper()
    flag = False
    for diccionario in lista_diccionario:
        clave = list(diccionario.keys())[0]
        if codigo == diccionario[clave]:
            flag = True
            break
    
    if flag == True:
        print("El código ya se encuentra asociado a otro curso. Intente nuevamente.")
        return
    
    nombre_curso = validacion_len("Ingrese el nombre del curso: ")
    if nombre_curso == 0:
        print("El nombre del curso no puede estar vacío.")
        return
    
    idioma_curso =  validacion_len("Ingrese el idioma del curso: ")
    if idioma_curso == 0:
        print("El idioma no puede estar vacío.")
        return
    
    duracion_curso = validacion_numero("Ingrese la duración del curso: ")
    if duracion_curso == False:
        print("La duración del curso debe ser un número entero positivo mayor a 0.")
        return

    cert_curso = input("Indique si el curso es certificado(Si/No): ").lower()
    if cert_curso == "si":
        cert_curso = True
    elif cert_curso == "no":
        cert_curso = False
    else:
        print("Debe ingresar solo si o no para indicar si el curso está certificado.")
        return
    

    modalidad_curso = validacion_len("Ingrese la modalidad del curso (Debe ser presencial u online): ")
    if modalidad_curso == 0:
        print("La modalidad no puede estar vacía.")
        return
    else:
        if modalidad_curso.lower() != "presencial" and modalidad_curso.lower() != "online":
            print("La modalidad debe ser presencial u online. Intente nuevamente.")
            return
        
    precio_curso = validacion_numero("Ingrese el valor del curso: ")
    if precio_curso == False:
        print("El valor del curso debe ser un número entero positivo mayor a 0.")
        return
    elif precio_curso <= 100000:
        print("Valor del curso debe ser mínimo 100 mil pesos.")
        return
    
    vacantes_curso = validacion_numero("Ingrese el número de vacantes: ")
    if vacantes_curso == False:
        print("El número de vacantes debe ser un número entero positivo mayor a 0.")
        return
    elif vacantes_curso < 10 or vacantes_curso > 25:
        print("Las vacantes del curso deben ser entre 10 a 25 participantes.")
        return
    
    curso_3 = {codigo: [nombre_curso, idioma_curso, duracion_curso, cert_curso, modalidad_curso]}
    vacantes_3 = {codigo: [precio_curso, vacantes_curso]}

    lista_diccionario.append(curso_3)
    lista_vacantes.append(vacantes_3)
    print("Curso creado exitosamente.")

def  eliminar_curso(lista_diccionario, lista_vacantes):
    codigo_eliminar = input("Ingrese el código del curso a eliminar: ").upper()
    for codigo in lista_diccionario:
        clave = list(codigo.keys())[0]
        if clave == codigo_eliminar:
            lista_diccionario.remove(codigo)
            for vacante in lista_vacantes:
                clave_vacante = list(vacante.keys())[0]
                if clave_vacante == codigo_eliminar:
                    lista_vacantes.remove(vacante)
                    print("Curso eliminado exitosamente.")
                    return

print("ACADEMIA DE IDIOMAS GLOBAL SPEAK")

while True:
    print("1. Cupos por idioma.\n" \
    "2. Buscar cursos por rango de precio.\n" \
    "3. Actualizar precio.\n" \
    "4. Agregar curso.\n" \
    "5. Eliminar curso.\n" \
    "6. Salir.")

    op = input("Ingrese la opción a realizar: ")

    if op == "1":
        buscar_idioma(lista_diccionario, lista_vacantes)
    elif op == "2":
        buscar_precio(lista_diccionario, lista_vacantes)
    elif op == "3":
        actualizar_precio(lista_vacantes)
    elif op == "4":
        agregar_curso(lista_diccionario, lista_vacantes)
    elif op == "5":
        eliminar_curso(lista_diccionario, lista_vacantes)
    elif op == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Debe ingresar una opcion entre el 1 o 6. Intente nuevamente.")

print("Gracias por usar nuestros sistemas.")
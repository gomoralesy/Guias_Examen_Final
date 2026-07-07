curso_1 = {"C001": ["Ingles Inicial", "Ingles", 4, True, "Online"]}
curso_2 = {"C002": ["Frances Basico", "Frances", 6, False, "Presencial"]}

vacantes_1 = {"C001": [149990, 20]}
vacantes_2 = {"C002": [189990, 10]}

lista_diccionario = [curso_1, curso_2]
lista_vacantes = [vacantes_1, vacantes_2]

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
                    print(f"Modalidad: {diccionario[clave][4]}")
                    print(f"Precio: ${vacante[clave][0]}")
                    print(f"Vacantes disponibles: {vacante[clave][1]}")
                    print("=========================================")

def buscar_precio(lista_diccionario, lista_vacantes):
    try:
        precio_min = int(input("Ingresa el precio mínimo de búsqueda: "))
        precio_max = int(input("Ingresa el precio máximo de búsqueda: "))
    except ValueError:
        print("Por favor, ingresa un número válido para el precio.")
        return
    for precio in lista_vacantes:
        clave_precio = list(precio.keys())[0]
        if precio[clave_precio][0] >= precio_min and precio[clave_precio][0] <= precio_max:
            for diccionario in lista_diccionario:
                clave_diccionario = list(diccionario.keys())[0]
                if clave_diccionario == clave_precio:
                    print(f"Curso: {diccionario[clave_diccionario][0]}")
                    print(f"Idioma: {diccionario[clave_diccionario][1]}")
                    print(f"Duracion: {diccionario[clave_diccionario][2]} meses")
                    print(f"Modalidad: {diccionario[clave_diccionario][4]}")
                    print(f"Precio: ${precio[clave_precio][0]}")
                    print(f"Vacantes disponibles: {precio[clave_precio][1]}")
                    print("==================================")

def actualizar_precio(lista_vacantes):
    codigo = input("Ingresa el código del curso a actualizar: ")
    for vacante in lista_vacantes:
        clave_vacante = list(vacante.keys())[0]
        if clave_vacante == codigo:
            print("Curso encontrado.")
            nuevo_precio = int(input("Ingrese el nuevo precio del curso: "))
            vacante[clave_vacante][0] = nuevo_precio

def agregar_curso(lista_diccionario, lista_vacantes):
    codigo = input("Ingresa el codigo del curso: ")
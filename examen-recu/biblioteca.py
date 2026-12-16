# Examen de repaso de Python

# 1. Información general

# TUPLA -> Datos fijos de la biblioteca: nombre, CIF y ciudad
BIBLIOTECA_INFO = ("Biblioteca Central Cervantes", "G-87654321", "Sevilla")

# LISTA -> Listado de secciones [Nombre de seccion, Numero libros]
secciones = [["Narrativa", 120],["Infantil", 45]]

# DICCIONARIO -> Listado de secciones con sus libros: titulo del libro y precio
catalogo_dict = {
    "Ciencia":[["Cosmos", 22.5],["Brevisima historia del tiempo", 18.0]],
    "Poesia":[["Veinte poemas de amor", 9.5]]
}

# 2. Menu Principal

def mostrar_menu():

    print("DATOS BIBLIOTECA: " + BIBLIOTECA_INFO[0] + 
    "CIF: " + BIBLIOTECA_INFO[1] + 
    "Ciudad: " + BIBLIOTECA_INFO[2])
    print("=== GESTION INTERNA - " + BIBLIOTECA_INFO[0] + "===")
    print("1. Añadir nueva seccion")
    print("2. Imprimir: secciones, numero de libros y el numero total de libros de la biblioteca.")
    print("3. Imprimir: catalogo de libros y el titulo del libro con un precio mayor.")
    print("4. Salir")


# 3. Funciones

# 3.1. y 3.2. Funcion de añadir nueva seccion

def anadir_funcion():

    nombre = input("Introduce el nombre de la seccion: ")
    nombre = nombre.strip() # quita los espacios
    nombre = nombre.capitalize() # pone la primera letra en mayusculas

    #comprobar si la seccion ya existe
    existe = False #pensamos q no existe

    for seccion in secciones:
        if seccion[0] == nombre:
            existe = True

    if existe == True: # si coincide con el que ha escrito el usuario ya existe
        print("Error: La seccion: " + nombre + " ya existe en el sistema")    
    else: # sino existe, pedimos el numero de libros

        try:
            cantidad = int(input("Introduce el numero de libros: "))

            secciones.append([nombre, cantidad]) #añade un elemento al final de la lista
            
            print("Seccion '" + nombre + "' registrada correctamente")

        except ValueError:
            print("Error: El numero de libros debe ser un numero entero.")  

# 3.3. Imprimir: secciones, numero de libros y el numero total de libros de la biblioteca.

def listado_secciones():

    print("---LISTADO DE SECCIONES---")

    total = 0

    for seccion in secciones: # recorro las secciones
    # con str lo paso a texto pa poder unirlo
    # aunq sean mas de una seccion estamos recorriendo todas en esas posiciones
        print("Seccion: " + seccion[0] + " - Numero de libros: " + str(seccion[1]))

        total = total + seccion[1] #suma al total solo esa posicion, el numero de libros

    print("TOTAL DE LIRBOS EN LA BIBLIOTECA: " + str(total)) #imprime aqui solo el nº de libros 


# 3.4. Imprimir: catalogo de libros y el titulo del libro con un precio mayor.

def mostrar_catalogo():

    print("---CATALOGO POR SECCIONES---")

    titulo_mayor = ""
    precio_mayor = 0

    for nombre_seccion in catalogo_dict: #seccion es la clave -> Ciencia y Poesia
        libros = catalogo_dict[nombre_seccion] # la lista de libros de esa seccion

        print("Seccion: " + nombre_seccion) # Ciencia y Poesia

        for libro in libros: # cada libro es [titulo, precio]
            titulo = libro[0]
            precio = libro[1]

            print(" Libro: " + titulo + " - Precio: " + str(precio) + "€")

            if precio > precio_mayor:
                precio_mayor = precio
                titulo_mayor = titulo

    print(" El libro con el mayor precio es: " + titulo_mayor 
    + "con un precio de " + str(precio_mayor) + "euros.")      


# 3.5. Salir

def salir():
    print("Saliendo del sistema de " + BIBLIOTECA_INFO[0] + "...")


# Programa Principal:

seguir = True

while seguir == True: #mientras seguir valga True, el menu se repite

    mostrar_menu()

    try:
        opcion = int(input("Elige una opcion (1-4): "))

        if opcion == 1:
            anadir_funcion()
        elif opcion == 2:
            listado_secciones()
        elif opcion == 3:
            mostrar_catalogo()
        elif opcion == 4:
            salir()

            seguir = False # lo ponemos en False para q el bucle termine

        else:
            # es un numero pero no del 1 al 4
            print("Opcion no valida. Elige un numero del 1 al 4.")

    except ValueError: # se ejecuta si el usuario escribio algo q NO es un numero
        print("Error: Debes escribir un numero del 1 al 4.")                



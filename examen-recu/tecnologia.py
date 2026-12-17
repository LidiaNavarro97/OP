# Datos de la empresa -> Tupla
EMPRESA_INFO = ("Tech Solutions S.L.", "B-12345678", "Madrid")

# Lista Departamentos -> [Nombre departamento, Numero personas]
departamentos = [ ["Informatica", 12], ["Recursos Humanos", 4] ]

# Diccionario Departamentos: [producto, precio]
inventario_dict = { 
    "Electronica": [["Televisor", 450.0], ["Movil", 300.0]], 
    "Hogar": [["Microondas", 120.0]] }


# menu
def mostrar_menu():

    print("DATOS EMPRESA: " + EMPRESA_INFO[0] + " - CIF: " + EMPRESA_INFO[1] + "Ciudad: " + EMPRESA_INFO[2])
    print("=== GESTION INTERNA - " + EMPRESA_INFO[0] + " ===")
    print("1. Anadir nuevo departamento")
    print("2. Imprimir: departamentos, número de personas y el número total de empleados de la empresa.")
    print("3. Imprimir: inventario de productos y el nombre del producto con un precio mayor.")
    print("4. Salir")


def anadir_departamento():

    nombre = input("Introduce el nombre del departamento: ")
    nombre = nombre.strip()
    nombre = nombre.capitalize()

    existe = False #pensamos que el dept no exista

    for dept in departamentos:
        if departamentos[0] == nombre:
            existe = True

    if existe == True:
        print("El departamento " + nombre + " ya existe.")

    else:

        try:        

            numero = int(input("Introduce el numero de trabajadores: "))

            departamentos.append([nombre, numero])

            print("Departamento " + nombre + "registrado correctamente. ")

        except ValueError:    

            print("El departamento " + nombre + " ya existe en el sistema.")

def mostrar_departamentos():

    print(" --- LISTADO DE DEPARTAMENTOS --- ")

    total = 0

    for dept in departamentos:

        print(" Departamento: " + dept[0] + " - Numero de personas: " + str(dept[1]))

        total = total + dept[1]

    print( " TOTAL DE EMPLEADOS EN LA EMPRESA: " + str(total))


def listar_inventarios():

    titulo_mayor = ""
    precio_mayor = 0

    for inventario in inventario_dict:
        productos = inventario_dict[inventario]

        print("Departamento: " + inventario)

        for producto in productos:
            prod = producto[0]
            precio = producto[1]

            print("Producto: " + prod + " - Precio: " + str(precio) + "€")

            if precio > precio_mayor:
                precio_mayor = precio
                titulo_mayor = prod

    print("El producto con el mayor precio es: " + titulo_mayor +  
          "con un precio de " + str(precio_mayor))    


def salir():
    print("Saliendo del sistema ... ")

#principal

seguir = True

while seguir == True:

    mostrar_menu()

    try:

        opcion = int(input("Elige una opcion (1-4)"))

        if opcion == 1:
            anadir_departamento()
        if opcion == 2:
            mostrar_departamentos()
        if opcion == 3:
            listar_inventarios()
        if opcion == 4:
            salir()
            seguir = False            

    except ValueError:
        print("Error")    
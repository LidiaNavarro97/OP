EMPRESA_INFO = ("Tech Solutions S.L.", "B-12345678", "Madrid") 

# [Nombre Departamento, Numero Personas]
departamentos = [ ["Informatica", 12], ["Recursos Humanos", 4] ] 

# Departamentos [Nombre del producto, Precio]
inventario_dict = { 
    "Electronica": [["Televisor", 450.0], ["Movil", 300.0]], 
    "Hogar": [["Microondas", 120.0]] }


def mostrar_menu():

    print("DATOS EMPRESA: " + EMPRESA_INFO[0] + " CIF: " + EMPRESA_INFO[1] + " Ciudad: " + EMPRESA_INFO[2])
    print( " ===GESTION INTERNA - " + EMPRESA_INFO[0] + " ===")
    print("1. Anadir nuevo departamento")
    print("2. Imprimir: departamentos, número de personas y el número total de empleados de la empresa.")
    print("3. Imprimir: inventario de productos y el nombre del producto con un precio mayor.")
    print("4. Salir")



def anadir_departamento():

    nombre = input("Introduce el nombre del departamento: ")
    numero = int(input("Introduce el numero de trabajadores: "))

    departamentos.append([nombre, numero])

    print("Departamento  " + nombre + " registrado correctamente.")


def listar_departamentos():

    print("---LISTADO DE DEPARTAMENTOS---")

    total = 0

    for dpt in departamentos:
        print("Departamento: " + dpt[0] + " - Numero de personas: " + str(dpt[1]))

        total = total + dpt[1]
    
    print(" TOTAL EMPLEADOS EN LA EMPRESA: " + str(total))


def inventario_departamentos():

    print("--- INVENTARIO POR DEPARTAMENTOS ---")

    mayor_prod = ""
    mayor_precio = 0

    for inventario in inventario_dict:
        dep = inventario_dict[inventario]

        print("Departamento:  " + inventario)

        for producto in dep:
            nombre = producto[0]
            precio = producto[1]

            print(" Producto: " + nombre + " - Precio: " + str(precio) + " euros") 

            if precio > mayor_precio:
                mayor_prod = nombre
                mayor_precio = precio

    print("El producto con el mayor precio es: " + mayor_prod + " con un precio de " + str(mayor_precio) + " euros.")        



def salir():
    print("Saliendo de ....")



# MOTOR PRINCIPAL

seguir = True

while seguir == True:

    mostrar_menu()
    
    try:
        opcion = int(input("Elige una opcion del 1 al 4: "))

        if opcion == 1:
            anadir_departamento()
        elif opcion == 2:
            listar_departamentos()
        elif opcion == 3:
            inventario_departamentos()    
        elif opcion == 4:
            salir()    
            seguir = False
        else:
            print("Error")    

    except ValueError:
        print("Error -> Elige un numero del 1 al 4.") 



   

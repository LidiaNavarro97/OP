import datos
import alertas
import personas
import academico


# MENU PRINCIPAL

def mostrar_menu():
    
    print("SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO")
    
    
    lista_alertas = alertas.calcular_alertas()
    if len(lista_alertas) > 0:
        print("[!] ALERTAS Y ESTADO DEL CENTRO:")
        for alerta in lista_alertas:
            print("    [!] ALERTA:", alerta)
        print("=" * 70)
 
    print("1. Alta de Alumno")
    print("2. Alta de Profesor")
    print("3. Alta de Conserje")
    print("4. Alta de Personal de Limpieza")
    print("5. Baja de Alumno")
    print("6. Baja de Profesor")
    print("7. Baja de Conserje")
    print("8. Baja de Personal de Limpieza")
    print("9. Cambiar Turno (Conserjería / Limpieza)")
    print("10. Cambiar Zona Asignada (Personal de Limpieza)")
    print("11. Asignar Profesor a Asignatura")
    print("12. Introducir / Modificar Nota Individual")
    print("13. Introducción Masiva de Notas por Grupo")
    print("14. Imprimir Expediente de Alumno")
    print("15. Guardar Cambios y Salir")
    print("===========================================================")


    def main():
    datos.cargar_datos() # leo el Excel al empezar
 
    seguir = True  # mientras sea True el menú se repite
    while seguir:
        mostrar_menu()
 
        # si escribe letras en vez de un número, no se rompe el programa
        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            opcion = 0 #0 no es ninguna opción, se va al "case _"
 
        match opcion:
            case 1:
                personas.alta_alumno()
            case 2:
                personas.alta_profesor()
            case 3:
                personas.alta_conserje()
            case 4:
                personas.alta_limpieza()
            case 5:
                personas.baja_alumno()
            case 6:
                personas.baja_profesor()
            case 7:
                personas.baja_conserje()
            case 8:
                personas.baja_limpieza()
            case 9:
                personas.cambiar_turno()
            case 10:
                personas.cambiar_zona()
            case 11:
                academico.asignar_profesor()
            case 12:
                academico.nota_individual()
            case 13:
                academico.notas_masivas()
            case 14:
                academico.imprimir_expediente()
            case 15:
                datos.guardar_datos()
                print("Hasta pronto!!!")
                seguir = False # el while termina
            case _:
                print("Opción no válida. Escribe un número del 1 al 15.")
 
 
# esto hace que el main() se ejecute solo al lanzar este archivo directamente
if __name__ == "__main__":
    main()
 

 
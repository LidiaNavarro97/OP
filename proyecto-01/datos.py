import os
import pandas as pd
import config
 
# Listas vacías q se llenan al llamar a cargar_datos()
alumnos = []
profesores = []
conserjes = []
limpieza = []
asignaturas = []
notas = [] 

def limpiar_valor(valor):
    # las celdas vacias del excel llegan como NaN, las cambio por Nones
    if pd.isna(valor):
        return None
    return valor


def leer_hoja(hojas, nombre_hoja, columnas, lista_destino):
    """Lee una pestaña del Excel y mete cada fila ,como diccionario, en la lista"""
    tabla = hojas[nombre_hoja]
    for registro in tabla.to_dict("records"):
        fila = {}
        for columna in columnas:
            fila[columna] = limpiar_valor(registro[columna])
        lista_destino.append(fila)    


def cargar_datos():
    """Lee el Excel y rellena todas las listas"""
    # si ya hemos guardado antes, seguimos con ese archivo y si no, con el inicial
    if os.path.exists(config.ARCHIVO_SALIDA):
        archivo = config.ARCHIVO_SALIDA
    else:
        archivo = config.ARCHIVO_ENTRADA
 
    # sheet_name=None lee todas las pestañas del tiron
    hojas = pd.read_excel(archivo, sheet_name=None)        

    # vacio las listas por si acaso y las llenamos
    alumnos.clear()
    profesores.clear()
    conserjes.clear()
    limpieza.clear()
    asignaturas.clear()
    notas.clear()

    leer_hoja(hojas, "Alumnos", config.COLUMNAS_ALUMNOS, alumnos)
    leer_hoja(hojas, "Profesores", config.COLUMNAS_PROFESORES, profesores)
    leer_hoja(hojas, "Conserjeria", config.COLUMNAS_CONSERJES, conserjes)
    leer_hoja(hojas, "Limpieza", config.COLUMNAS_LIMPIEZA, limpieza)
    leer_hoja(hojas, "Asignaturas", config.COLUMNAS_ASIGNATURAS, asignaturas)
    leer_hoja(hojas, "Notas", config.COLUMNAS_NOTAS, notas)

    # si un profesor no tiene asignaturas, el campo vendría vacío osea None
    # lo cambiamos por un texto vacío "" para poder añadirle texto después
    for profesor in profesores:
        if profesor["asignaturas_impartidas"] is None:
            profesor["asignaturas_impartidas"] = ""
 
    print("Datos cargados desde:", archivo)
import os
import json

#Para saber cuál es la carpeta raíz del proyecto
CARPETA_PROYECTO = os.path.dirname(os.path.abspath(__file__))
RUTA_JSON = os.path.join(CARPETA_PROYECTO, "plantas.json")

#Lee el archivo JSON y devuelve la lista de plantas
def cargar_base_de_datos():
    try:
        with open(RUTA_JSON, "r", encoding="utf-8") as archivo:
            plantas = json.load(archivo)
            print(f"Se han cargado {len(plantas)} plantas desde el JSON.")
            return plantas
    except Exception as e:
        print("Error al cargar el archivo plantas", e)
        return []
    
#Construye la ruta absoluta para una imagen dentro de assets/fotos_plantas.
def obtener_ruta_imagen(nombre_imagen):
    return os.path.join(CARPETA_PROYECTO, "assets", "fotos_plantas", nombre_imagen)
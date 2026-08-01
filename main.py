from pathlib import Path
import shutil
from datetime import datetime

# Guardamos la ruta que queremos ordenar en una variable
carpeta_a_organizar = Path("C:/faseDosPython/organizador/zona_pruebas")

# El log vive junto al script, NO dentro de la carpeta que se organiza.
# Path(__file__).resolve().parent es estable sin importar desde qué directorio
ARCHIVO_LOG = Path(__file__).resolve().parent / "registro.txt"

# Extensiones que serán validas por el programa y las usa en un diccionario 'reglas' que se usara para validar si las extensiones se encuentran ahi
extensiones_documentos = ['.pdf', '.docx', '.txt']
extensiones_imagenes = ['.gif', '.jpg', '.png']
reglas = {
    'Documentos': extensiones_documentos,
    'Imágenes': extensiones_imagenes
}

# Función para registrar en la bitácora cualquier evento del programa, identificado por su tipo (MOVIMIENTO / CARPETA_CREADA / COLISION)
def registrar_evento(tipo: str, detalle: str) -> None:
    momento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(ARCHIVO_LOG, "a", encoding="utf-8") as archivo:
        archivo.write(f"[{momento}] {tipo} | {detalle}\n")

# Función para obtener todos los archivos de la ruta que le pasemos
def recolectar_archivos(carpeta: Path) -> list[Path]:
    try:
        lista_archivos = []
        for elemento in carpeta.iterdir():
            if elemento.is_dir():
                continue
            if elemento.resolve() == ARCHIVO_LOG:  # nunca me organizo a mí mismo
                continue
            lista_archivos.append(elemento)
        return lista_archivos

    except FileNotFoundError:
        print("La ruta ingresada no es valida")
        return []

# Función para obtener el destino al que se moverán los archivos en base a su extensión
def obtener_destino(extension: str, reglas: dict) -> str:
    for destino, extensiones in reglas.items():
        if extension in extensiones:
            return destino
    return "Otros"

# Función para mostrar un plan de movimientos finales a donde se moverán los archivos antes de hacer algo
def mostrar_plan_movimientos(archivos: list[Path], reglas: dict) -> None:
    print("PLAN DE MOVIMIENTOS")
    for archivo in archivos:
        destino = obtener_destino(archivo.suffix, reglas)
        print(f"El archivo {archivo.name} va a ir en la carpeta {destino}")

# Función para crear una carpeta nueva mostrando mensajes descriptivos para el caso que ya exista o no
def crear_carpeta(carpeta_base: Path, nombre_destino: str) -> bool:
    carpeta_nueva = carpeta_base / nombre_destino
    if carpeta_nueva.exists():
        return False
    carpeta_nueva.mkdir(parents=True, exist_ok=True)
    registrar_evento("CARPETA_CREADA", f"{carpeta_nueva}")
    return True

# Función para mover los archivos a la ruta destino especificada
def mover_archivo(archivo: Path, carpeta_destino: Path) -> None:
    ruta_final = carpeta_destino / archivo.name
    origen = archivo.resolve()  # se captura ANTES de mover

    if ruta_final.exists():
        print(f"Ya existe ese archivo en la ruta: {ruta_final}. No se movió")
        registrar_evento("COLISION", f"{origen} -> {ruta_final} (destino ocupado, no se movió)")
        return

    shutil.move(archivo, ruta_final)
    print(f"El archivo se movió a la siguiente ruta: {ruta_final}")
    registrar_evento("MOVIMIENTO", f"{origen} -> {ruta_final.resolve()}")

# Función para organizar los archivos llamando las funciones anteriores para orquestar
def organizar_archivos(carpeta: Path, reglas: dict, modo_simulacion: bool) -> None:
    archivos_recolectados = recolectar_archivos(carpeta)
    if not archivos_recolectados:
        print("No hay nada por organizar")
        return
    mostrar_plan_movimientos(archivos_recolectados, reglas)
    if modo_simulacion:
        return
    # Obtenemos la extension de los archivos para obtener su destino, verificamos que exista la carpeta y después movemos el archivo
    for archivo in archivos_recolectados:
        extension = archivo.suffix
        destino = obtener_destino(extension, reglas)
        if crear_carpeta(carpeta, destino):
            print(f"Se creo la carpeta {destino}")
        carpeta_destino = carpeta / destino
        mover_archivo(archivo, carpeta_destino)

if __name__ == "__main__":
    organizar_archivos(carpeta_a_organizar, reglas, modo_simulacion=False)
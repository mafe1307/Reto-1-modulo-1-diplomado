from pathlib import Path
import shutil

# Rutas base
BASE_DIR = Path(__file__).parent
LANDING_DIR = BASE_DIR / "landing"
BRONZE_DIR = BASE_DIR / "bronze"
BAD_DATA_DIR = BASE_DIR / "bad_data"

# Asegurar que las carpetas de salida existan
BRONZE_DIR.mkdir(exist_ok=True)
BAD_DATA_DIR.mkdir(exist_ok=True)

# Iterar sobre todos los archivos en landing/
for archivo in LANDING_DIR.iterdir():
    try:
        # Procesar solo archivos
        if archivo.is_file():
            tamaño = archivo.stat().st_size

            if tamaño > 0:
                # Archivo válido → bronze
                shutil.move(str(archivo), BRONZE_DIR / archivo.name)
                print(f"Procesado: {archivo.name} -> Bronze")
            else:
                # Archivo vacío → bad_data
                shutil.move(str(archivo), BAD_DATA_DIR / archivo.name)
                print(f"Rechazado: {archivo.name} -> Bad Data")

    except Exception as error:
        # El error se registra, pero el proceso continúa
        print(f"Error procesando {archivo.name}: {error}")

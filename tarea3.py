import os

# === CONFIGURACIÓN ===
# Ruta de la carpeta 
directorio = "D:/IACC/16 Procesos Informáticos/Semana 3/logs"

# Nombre base para el renombrado
nombre = "jocelyn_rodriguez"

# === PROCESO ===

# 1. Verificar que la carpeta exista
if not os.path.exists(directorio):
    print(f"El directorio {directorio} no existe.")
    exit()

# 2. Filtrar solo los archivos que terminen en .log o .LOG
archivos = [f for f in os.listdir(directorio) if f.lower().endswith(".log")]

# 3. Si no hay archivos .log, avisar y terminar
if not archivos:
    print("No se encontraron archivos .log en el directorio.")
    exit()

# 4. Ordenar los archivos para que el renombrado sea consistente
archivos.sort()

# 5. Recorrer los archivos y renombrarlos con el formato nombre_apellido_numero.log
contador = 1
for archivo in archivos:
    nuevo_nombre = f"{nombre}_{contador}.log"
    ruta_antigua = os.path.join(directorio, archivo)
    ruta_nueva = os.path.join(directorio, nuevo_nombre)
    
    os.rename(ruta_antigua, ruta_nueva)
    print(f"Renombrado: {archivo} → {nuevo_nombre}")
    
    contador += 1

print("\n✅ Proceso completado. Archivos renombrados correctamente.")


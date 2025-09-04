import os

# Cambiar estos valores por nombre y apellido
nombre = "krisna"
apellido = "ahumada"

directorio = '.'

archivos_log = [f for f in os.listdir(directorio) if f.endswith('.log')]

for idx, archivo in enumerate(archivos_log, start=1):
    nuevo_nombre = f"{nombre}_{apellido}_{idx}.log"
    os.rename(os.path.join(directorio, archivo), os.path.join(directorio, nuevo_nombre))
    print(f"Renombrado: {archivo} -> {nuevo_nombre}")
